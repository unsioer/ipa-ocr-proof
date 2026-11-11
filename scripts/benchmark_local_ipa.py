# -*- coding: utf-8 -*-
"""Prepare blind Calamari input and score preserved outputs with existing metrics."""
import argparse
import collections
import json
import shutil
import tarfile
import unicodedata
from pathlib import Path

from benchmark_ocr_api import digest, read_rows, score, dump
from evaluate_confirmed import write_csv
from postprocess_ipa import postprocess, PIPELINE

ROOT = Path(__file__).absolute().parents[1]
RUN = ROOT / 'data/local_ocr_benchmarks/calamari-20261109'
MODELS = ROOT / 'data/local_ocr_models'
REPORT = ROOT / 'reports/local-ipa-benchmark-20261109'
API_RUN = ROOT / 'data/api_benchmarks/glm53flash-low-full-20261109'


def prepare():
    manifest = json.loads((API_RUN / 'manifest.json').read_text(encoding='utf-8'))
    reference = API_RUN / 'reference.csv'
    if digest(reference.read_bytes()) != manifest['reference_export_sha256']:
        raise ValueError('reference hash mismatch')
    RUN.mkdir(parents=True, exist_ok=True)
    if (RUN / 'manifest.json').exists():
        raise FileExistsError('Run already prepared; do not overwrite')
    selection = manifest['identity']['selection']
    for s in selection:
        if digest(Path(s['image']).read_bytes()) != s['image_sha256']:
            raise ValueError('image hash mismatch')
    shutil.copyfile(reference, RUN / 'reference.csv')
    dump(RUN / 'selection.json', selection)
    dump(RUN / 'smoke-selection.json', selection[:3])
    target = MODELS.absolute()
    with tarfile.open(MODELS / 'idiotikon.tar.gz') as archive:
        for member in archive.getmembers():
            dest = (target / member.name).absolute()
            if target not in dest.parents or member.issym() or member.islnk() or '..' in Path(member.name).parts:
                raise ValueError('unsafe archive path')
        archive.extractall(target)
    model_sources = json.loads((MODELS / 'sources.json').read_text(encoding='utf-8'))
    weights = {str(p.relative_to(MODELS)): digest(p.read_bytes()) for p in MODELS.rglob('*') if p.is_file()}
    dump(RUN / 'manifest.json', dict(reference_sha256=digest(reference.read_bytes()), selection=selection,
         model_sources=model_sources, weight_sha256=weights, postprocessing=PIPELINE, postprocessing_sha256=digest((ROOT/'scripts/postprocess_ipa.py').read_bytes()),
         worker_sha256=digest((ROOT/'scripts/run_calamari_blind.py').read_bytes()),
         device='CPU', input_policy='original unmodified cell crops; no gold, OCR, dialect or headword input; no fine tuning'))
    print('Prepared', len(selection), 'images')


def evaluate():
    manifest = json.loads((RUN/'manifest.json').read_text(encoding='utf-8'))
    if digest((RUN/'reference.csv').read_bytes()) != manifest['reference_sha256']:
        raise ValueError('reference changed')
    if digest((ROOT/'scripts/postprocess_ipa.py').read_bytes()) != manifest['postprocessing_sha256']:
        raise ValueError('postprocessing changed')
    rows = read_rows(RUN/'reference.csv')
    certain = {r['record_id'] for r in rows if '/?' not in r['人工识别结果'] and '[?]' not in r['人工识别结果'] and r['人工存疑'] != 'True'}
    REPORT.mkdir(parents=True, exist_ok=True)
    results=[]; metrics=[]; confusions=[]; codec_rows=[]
    api_results=read_rows(ROOT/'reports/api-benchmark-20261109-v10-final/模型识别结果.csv')
    api_success={m:{r['record_id'] for r in api_results if r['model_id']==m and r['status']=='success'} for m in {r['model_id'] for r in api_results}}
    api_common=certain.intersection(*api_success.values())
    for mid, checkpoint in [(base+suffix,MODELS/('ocr-ipa/best.ckpt.json' if base=='ocr-ipa' else 'idiotikon/0.ckpt.json')) for suffix in ['', '-interior', '-grid', '-grid-long', '-binary'] for base in ['ocr-ipa','idiotikon-ensemble']]:
        path=RUN/(mid+'.jsonl')
        if not path.exists():
            continue
        predictions=[json.loads(s) for s in path.read_text(encoding='utf-8').splitlines() if s.strip()]
        if len({r['record_id'] for r in predictions}) != len(predictions):
            raise ValueError('duplicate predictions')
        if {r['record_id'] for r in predictions} - {r['record_id'] for r in rows}:
            raise ValueError('unknown record')
        latest={(mid,r['record_id']):r for r in predictions}
        success={r['record_id'] for r in predictions}
        for stage in ['before','after']:
            for group in ['all','pilot','later','api_common']:
                ids=(api_common & success) if group=='api_common' else {r['record_id'] for r in rows if r['record_id'] in certain & success and (group=='all' or (int(r['PDF页'])<=31)==(group=='pilot'))}
                result, confusion=score(rows,latest,mid,stage,ids)
                metrics.append(dict(model_id=mid,stage=stage,group=group,success_cells=len(success),requested_cells=len(rows),**result))
                if group=='all':
                    confusions.extend(dict(model_id=mid,stage=stage,category=k[0],reference=k[1],prediction=k[2],count=v) for k,v in confusion.most_common())
        variant=next((v for v in ['grid-long','interior','grid','binary'] if mid.endswith('-'+v)),None)
        input_selection=json.loads((RUN/(variant+'-selection.json' if variant else 'selection.json')).read_text(encoding='utf-8'))
        inputs={r['record_id']:r for r in input_selection}
        for r in rows:
            event=latest.get((mid,r['record_id']))
            raw=event['ocr_raw'] if event else None
            post=postprocess(raw,r.get('调查点编号')) if event else None
            results.append(dict(model_id=mid,record_id=r['record_id'],编号=r['编号'],PDF页=r['PDF页'],status='success' if event else 'missing',ocr_raw=raw,postprocessed=post['value'] if post else None,human_reference=r['人工识别结果'],reference_uncertain=r['record_id'] not in certain,confidence=event.get('confidence') if event else None,image=next(s['image'] for s in manifest['selection'] if s['record_id']==r['record_id']),inference_image=inputs[r['record_id']]['image'],inference_image_sha256=inputs[r['record_id']]['image_sha256']))
        config=json.loads(checkpoint.read_text(encoding='utf-8'))
        charset=set(config['scenario']['data']['codec']['charset'])
        freq=collections.Counter(c for r in rows if r['record_id'] in certain for c in unicodedata.normalize('NFD',r['人工识别结果']) if not c.isspace())
        codec_rows.extend(dict(model_id=mid,character=c,codepoint=f'U+{ord(c):04X}',name=unicodedata.name(c,''),reference_count=n,in_codec=c in charset) for c,n in freq.most_common())
    if not results:
        raise ValueError('No model outputs')
    dump(REPORT/'evaluation.json',dict(reference_cells=len(rows),certain_cells=len(certain),metrics=metrics,manifest=manifest))
    write_csv(REPORT/'识别结果.csv',results,list(results[0]))
    write_csv(REPORT/'混淆.csv',confusions,['model_id','stage','category','reference','prediction','count'])
    write_csv(REPORT/'字符覆盖.csv',codec_rows,['model_id','character','codepoint','name','reference_count','in_codec'])
    flat=[]
    for m in metrics:
        item={k:m[k] for k in ['model_id','stage','group','success_cells','requested_cells','cells','exact_cells','exact_cell_accuracy','nfd_cer']}
        item.update({'cer_'+k:v for k,v in m['nfd_cer_counts'].items()})
        for cat in ['letter','diacritic','tone']:
            item[cat+'_errors']=m['errors'].get(cat,0)
            item[cat+'_reference_units']=m['reference_units'].get(cat,0)
        flat.append(item)
    write_csv(REPORT/'准确率.csv',flat,list(flat[0]))
    lines=['# IPA专用OCR本机评测','',f'固定{len(rows)}格，人工确定{len(certain)}格；其余保留但不进入主分母。CPU推理，无微调。原图不改，interior为独立派生裁切实验，非相同输入。模型输出未作人工/附标验证。', '', '| 模型 | 成功 | 阶段 | 确定样本 | NFD CER | 整格一致率 | 字母错 | 附标错 | 调值错 |','|---|---:|---|---:|---:|---:|---:|---:|---:|']
    for m in metrics:
        if m['group']=='all':
            lines.append(f"| {m['model_id']} | {m['success_cells']}/{len(rows)} | {m['stage']} | {m['cells']} | {m['nfd_cer']:.2%} | {m['exact_cell_accuracy']:.2%} | {m['errors'].get('letter',0)} | {m['errors'].get('diacritic',0)} | {m['errors'].get('tone',0)} |")
    lines += ['', 'NFD仅用于评分；不做NFKC。后处理v10包括读音位置ASCII数字转上标及原有A/E转换。字母、附标、调值沿用API实验分类对齐，CER独立计算。字符覆盖按NFD人工参考逐码位对照模型codec，覆盖不代表能正确识别。', '', 'OCR-IPA合成训练移除了声调标记，本书扫描/字体/调值存在域差异；不得把论文合成数据成绩当成本书成绩。Calamari为单行识别，原切片格线严重干扰归一化。interior采用固定图像规则裁掉边缘长直线并补白，不读取人工答案，转换位置及图像SHA保留在interior-transformations.json。尚未对全部派生切片作目视裁边校验，多行及汉字附注仍是限制。', '', '八组API共同成功且确定的1025格结果另见下表；准确率CSV还列早期参考人工的pilot与后续独立OCR的later。', '', '| 模型 | 输入 | 确定样本 | 后处理后CER | 后处理后整格一致率 |','|---|---|---:|---:|---:|']
    for m in metrics:
        if m['group']=='api_common' and m['stage']=='after':lines.append(f"| {m['model_id']} | {'二值化裁边' if m['model_id'].endswith('-binary') else '裁边派生图' if m['model_id'].endswith(('-interior','-grid','-grid-long')) else '原切片'} | {m['cells']} | {m['nfd_cer']:.2%} | {m['exact_cell_accuracy']:.2%} |")
    api_eval=json.loads((ROOT/'reports/api-benchmark-20261109-v10-final/evaluation.json').read_text(encoding='utf-8'))
    for m in api_eval['metrics']:
        if m['subset']=='common' and m['stage']=='after':lines.append(f"| {m['model_id']} | 原切片/API | {m['cells']} | {m['nfd_cer']:.2%} | {m['exact_cell_accuracy']:.2%} |")
    lines += ['', '来源： https://github.com/TUM-NLP/ocr-ipa ; https://github.com/Calamari-OCR/calamari_models 。模型文件及原始输出在忽略的data/local_ocr_models、data/local_ocr_benchmarks，来源commit和SHA见evaluation.json。Idiotikon使用实际存在权重的0–4五模型投票，发布包中的5.ckpt.json为无对应权重的残留文件，不计入。初次试跑及失败日志保留；未成功的试跑不计入正式候选。']
    lines += ['', '## 结论与运行限制','', '当前模型加输入管线尚不可用于本书生产OCR。二值化和裁框有改善，但仍有格线残留；不能把本次低分完全归因于模型能力。English控制图可正常输出hello world等，排除基本加载/解码完全损坏。公开OCR-IPA codec有ASCII 0–9，无上标1–5及ʅ/ɿ/ᴀ/ᴇ；后处理只能统一已有数字、A/E，无法补回漏识或纠正无依据的预测。', '', '这是按现有确认样本开展的适配探索，预处理方案在查看格框和运行表现后逐步增补，未设置独立预处理调参留出集，不应视作随机盲测。所有预处理不读取人工答案。binary为每图Otsu二值化后长线裁边，阈值/bbox/图片SHA见binary-transformations.json；interior/grid/grid-long为较早探索，均保留。', '', '独立环境：Python3.9、Calamari2.3.1、TensorFlow2.15.1、TensorFlow Addons0.22。Addons提示不在其官方支持的TF版本范围，Idiotikon为旧SavedModel也有兼容警告；日志及pip freeze保留。这是本机现有组合的实测，不等于作者推荐环境的复现。原OCR-IPA组完成1043条后，统计内存的Windows句柄代码报错，推理输出完整；后续组已修复该统计代码，原完整输出经审计保留，不伪造该组内存统计。', '', '## 文件与复算','', '`识别结果.csv`为BOM明细，`准确率.csv`含分类错误与CER S/D/I，`字符覆盖.csv`列codec缺口，`混淆.csv`列常见替换。`provenance-audit.json`为来源字节和覆盖审计，非人工校验。', '', '已有原始输出可用以下命令离线复算：', '', "```powershell", "& 'D:/Users/unsio/miniconda3/python.exe' -X utf8 scripts/benchmark_local_ipa.py evaluate", "& 'D:/Users/unsio/miniconda3/python.exe' -X utf8 scripts/verify_local_ipa_benchmark.py", "```", '', '重新推理须使用新的输出文件名（脚本拒绝覆盖）：', '', '```powershell', "& '.venv-ipa-ocr/Scripts/python.exe' -X utf8 scripts/run_calamari_blind.py --selection data/local_ocr_benchmarks/calamari-20261109/binary-selection.json --checkpoint data/local_ocr_models/ocr-ipa/best.ckpt --output data/local_ocr_benchmarks/calamari-20261109/new-ocr-ipa-binary.jsonl", '```']
    (REPORT/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('\n'.join(lines[:9]))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','evaluate']);args=p.parse_args()
    prepare() if args.action=='prepare' else evaluate()
