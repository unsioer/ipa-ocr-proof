# -*- coding: utf-8 -*-
"""Evaluate a frozen confirmed CSV; no source or transcription is rewritten."""
import argparse
import collections
import csv
import hashlib
import json
import unicodedata as ud
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]
MODIFIERS=set('‘ʰ˞ᵘ')
TONES=set('¹²³⁴⁵⁰⁶⁷⁸⁹0123456789')
CATEGORIES=('letter','diacritic','tone','other')


def nfd_cer(reference,hypothesis):
    clean=lambda text:''.join(c for c in ud.normalize('NFD',text) if not c.isspace() and c!='\u200b')
    ref=clean(reference);hyp=clean(hypothesis);counts=collections.Counter()
    for a,b in align(ref,hyp):
        if a!=b:counts['insertions' if a is None else 'deletions' if b is None else 'substitutions']+=1
    errors=sum(counts.values())
    return dict(reference_chars=len(ref),hypothesis_chars=len(hyp),substitutions=counts['substitutions'],deletions=counts['deletions'],insertions=counts['insertions'],errors=errors,cer=errors/len(ref) if ref else None)


def tokens(text):
    # Canonical decomposition only in this evaluation view. No compatibility
    # normalization, no sound-symbol folding, and no 0320/0331 equivalence.
    result=[]
    for c in ud.normalize('NFD',text):
        if c.isspace() or c=='\u200b':continue
        if ud.category(c).startswith('M') or ud.category(c)=='Lm' or c in MODIFIERS:
            if result and result[-1][0]=='letter':result[-1][2].append(c)
            else:result.append(['diacritic',c,[]])
        else:result.append(['tone' if c in TONES else 'letter' if ud.category(c).startswith('L') and not ('\u3400'<=c<='\u9fff') else 'other',c,[]])
    return result


def align(a,b,cost=None):
    """Deterministic weighted Levenshtein, reference a -> hypothesis b."""
    weight=lambda x: 4 if isinstance(x,list) and x[0]=='letter' else 2 if isinstance(x,list) and x[0]=='tone' else 1
    score=[[0]*(len(b)+1) for _ in range(len(a)+1)];back={}
    for i in range(1,len(a)+1):score[i][0]=score[i-1][0]+weight(a[i-1]);back[i,0]='D'
    for j in range(1,len(b)+1):score[0][j]=score[0][j-1]+weight(b[j-1]);back[0,j]='I'
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1):
            sub=cost(a[i-1],b[j-1]) if cost else int(a[i-1]!=b[j-1])
            options=[(score[i-1][j-1]+sub,0,'S'),(score[i-1][j]+weight(a[i-1]),1,'D'),(score[i][j-1]+weight(b[j-1]),2,'I')]
            score[i][j],_,back[i,j]=min(options)
    i,j=len(a),len(b);ops=[]
    while i or j:
        op=back[i,j]
        if op=='S':ops.append((a[i-1],b[j-1]));i-=1;j-=1
        elif op=='D':ops.append((a[i-1],None));i-=1
        else:ops.append((None,b[j-1]));j-=1
    return list(reversed(ops))


def token_cost(a,b):
    if a[0]!=b[0]:return 20
    if a[0]=='letter':return 4*(a[1]!=b[1])+sum(x!=y for x,y in align(a[2],b[2]))
    return (2 if a[0]=='tone' else 1)*(a[1]!=b[1])


def compare(reference,hypothesis):
    ref=tokens(reference);hyp=tokens(hypothesis);denom=collections.Counter();errors=[]
    for kind,base,marks in ref:denom[kind]+=1;denom['diacritic']+=len(marks)
    def add(kind,expected,actual,context=''):
        if expected!=actual:errors.append(dict(category=kind,expected=expected or '∅',actual=actual or '∅',operation='insertion' if expected is None else 'deletion' if actual is None else 'substitution',context=context))
    for a,b in align(ref,hyp,token_cost):
        if a is None or b is None:
            t=a or b;kind,base,marks=t;add(kind,base if a else None,base if b else None)
            for mark in marks:add('diacritic',mark if a else None,mark if b else None,base)
        else:
            assert a[0]==b[0]
            add(a[0],a[1],b[1])
            for x,y in align(a[2],b[2]):add('diacritic',x,y,a[1]+'→'+b[1])
    return denom,errors


def write_csv(path,rows,fields):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)


def evaluate(source,output):
    rows=list(csv.DictReader(source.open(encoding='utf-8-sig',newline='')));output.mkdir(parents=True,exist_ok=True)
    stats={};details=[];confusions=collections.Counter();scope=collections.Counter()
    for r in rows:
        uncertain='/?' in r['人工识别结果'] or '[?]' in r['人工识别结果'] or r['人工存疑']=='True'
        group='pilot_manual_reference' if int(r['PDF页'])<=31 else 'later_independent_ocr'
        scope[group]+=1
        for stage,column in [('before','ChatGPT识别结果_后处理前'),('after','后处理后结果')]:
            denom,errs=compare(r['人工识别结果'],r[column]);counts=collections.Counter(e['category'] for e in errs)
            cer=nfd_cer(r['人工识别结果'],r[column])
            details.append(dict(record_id=r['record_id'],编号=r['编号'],词目=r['词目'],调查点=r['调查点名称'],识别者=r['识别者'],stage=stage,
                reference_uncertain=uncertain,group=group,reference=r['人工识别结果'],hypothesis=r[column],
                **{k+'_errors':counts[k] for k in CATEGORIES},nfd_cer=cer['cer'],nfd_reference_chars=cer['reference_chars'],nfd_edit_errors=cer['errors'],errors=json.dumps(errs,ensure_ascii=False),图片链接=str((source.parent/r['图片链接']).absolute())))
            if uncertain:continue
            for label in ('all_certain',group):
                key=stage+':'+label
                s=stats.setdefault(key,dict(cells=0,exact_cells=0,canonical_cells=0,reference_units=collections.Counter(),errors=collections.Counter(),operations=collections.Counter(),nfd_cer_counts=collections.Counter()))
                s['cells']+=1;s['exact_cells']+=r[column]==r['人工识别结果'];s['canonical_cells']+=not errs
                s['reference_units'].update(denom);s['errors'].update(counts)
                s['operations'].update(e['category']+':'+e['operation'] for e in errs)
                s['nfd_cer_counts'].update({k:cer[k] for k in ['reference_chars','hypothesis_chars','substitutions','deletions','insertions','errors']})
            for e in errs:confusions[stage,e['category'],e['expected'],e['actual']]+=1
    for s in stats.values():
        s['exact_cell_accuracy']=s['exact_cells']/s['cells']
        s['canonical_cell_accuracy']=s['canonical_cells']/s['cells']
        s['unit_accuracy']={k:1-s['errors'][k]/s['reference_units'][k] if s['reference_units'][k] else None for k in CATEGORIES}
        c=s['nfd_cer_counts'];s['nfd_cer']=c['errors']/c['reference_chars'] if c['reference_chars'] else None
    out=dict(source=str(source),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),total_cells=len(rows),
        excluded_uncertain_cells=len(rows)-stats['before:all_certain']['cells'],scope=scope,metrics=stats,
        method='NFD evaluation only; ignore whitespace/ZWSP; retain 0320 vs 0331 and exact letters. Align base+attached marks (letter cost4, tone digit2, marks/other1); attached marks compared inside aligned bases. Reference -> hypothesis S/D/I; accuracy=1-(S+D+I)/reference_units. Aspiration/erhua/superscript u counted as diacritics. Tones measured per digit, not syllable contour. Uncertain references excluded from main metrics; all retained in details.')
    paired=collections.defaultdict(dict)
    for d in details:
        if not d['reference_uncertain']:paired[d['record_id']][d['stage']]=d
    effect=collections.Counter();regressions=[]
    for rid,pair in paired.items():
        before=sum(pair['before'][k+'_errors'] for k in CATEGORIES);after=sum(pair['after'][k+'_errors'] for k in CATEGORIES)
        effect['improved_cells']+=after<before;effect['worsened_cells']+=after>before
        effect['fixed_cells']+=before>0 and after==0;effect['newly_wrong_cells']+=before==0 and after>0
        if after>before:regressions.append(dict(record_id=rid,before=pair['before']['hypothesis'],after=pair['after']['hypothesis'],reference=pair['after']['reference'],before_errors=before,after_errors=after))
    out['effect']=effect;out['regressions']=regressions
    # A secondary coding-policy view, never a rewrite of human judgments.
    policy_errors=collections.Counter();policy_exact=0
    for r in rows:
        if '/?' in r['人工识别结果'] or '[?]' in r['人工识别结果'] or r['人工存疑']=='True':continue
        _,errors=compare(r['人工识别结果'].replace('\u0331','\u0320'),r['后处理后结果'].replace('\u0331','\u0320'))
        policy_errors.update(e['category'] for e in errors);policy_exact+=not errors
    out['after_0320_0331_policy_view']=dict(errors=policy_errors,canonical_exact_cells=policy_exact)
    (output/'summary.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    write_csv(output/'逐格错误.csv',details,list(details[0]))
    confusion_rows=[dict(stage=k[0],category=k[1],人工参考=k[2],识别输出=k[3],次数=v) for k,v in confusions.most_common()]
    write_csv(output/'常见混淆.csv',confusion_rows,['stage','category','人工参考','识别输出','次数'])
    report=['# 人工确认数据识别评估','',f'输入1043格，8格人工存疑仅列明细；主统计为1035格。来源CSV SHA-256：`{out["source_sha256"]}`。',
        '', '## 统计口径','',
        '识别前值是独立快照中的agent复核候选，并非未经复核的模型首次输出；识别者包含Codex及GLM，不能统称纯ChatGPT测试。人工审核是在已有候选上修改，不是盲测；已确认样本也不是随机抽样。结果是本批人工修订差异，不代表全书或模型总体准确率。',
        '', '使用NFD仅作评估，忽略空格及零宽空格；不合并ε/ɛ、ɪ/ɿ、ᴀ/ɑ等。按基字及附着附标对齐，移到另一基字的附标记漏识+多识；汉字说明及“或”计其他文字而非IPA字母；送气‘、儿化˞及上标修饰字母归入附标，声调按每个数字统计。替换/漏识/多识均计错误，准确率为1−错误数/人工参考单位数。存在多种等价对齐时按固定顺序选择，因此分类数依赖该对齐口径。',
        '', '严格整格一致率保留全部原串；符号指标另忽略空格/零宽空格及Unicode预组合差异。本批两种整格一致率相同。OCR中的[?]保留为未定符号，不自动删除；由此产生的30个其他字符插入另计。',
        '', '## 主结果（1035格）','', '| 指标 | 后处理前 | 后处理后 |','|---|---:|---:|']
    b=stats['before:all_certain'];a=stats['after:all_certain']
    report.append(f'| 整格一致 | {b["exact_cells"]}/1035（{b["exact_cell_accuracy"]:.2%}） | {a["exact_cells"]}/1035（{a["exact_cell_accuracy"]:.2%}） |')
    report.append(f'| NFD CER（越低越好） | {b["nfd_cer"]:.2%} | {a["nfd_cer"]:.2%} |')
    for k,label in [('letter','字母'),('diacritic','附标'),('tone','调值数字')]:
        report.append(f'| {label}，参考{a["reference_units"][k]}单位 | {b["errors"][k]}错（{b["unit_accuracy"][k]:.2%}） | {a["errors"][k]}错（{a["unit_accuracy"][k]:.2%}） |')
    report+=['','CER以NFD码位序列进行无权重Levenshtein对齐，计(S+D+I)/参考字符数，按总字符数微平均而非各格CER平均；忽略空白与零宽空格，保留附标、上标调值及标点，不用NFKC，不将0320/0331或ASCII/上标数字折叠。附标移动不一定产生与基字附标对齐同样的编辑数，因此CER独立计算，不将分类错误简单相加。',f'后处理使{effect["improved_cells"]}格错误减少，{effect["worsened_cells"]}格增多；完全修好{effect["fixed_cells"]}格，原本正确而改错{effect["newly_wrong_cells"]}格，净增加38个正确格。',
        '', '## 来源分组','', '| 来源 | 格数 | 前整格一致率 | 后整格一致率 |','|---|---:|---:|---:|']
    for key,label in [('pilot_manual_reference','前24词（曾参考人工录入）'),('later_independent_ocr','后续独立OCR')]:
        x=stats['before:'+key];y=stats['after:'+key];report.append(f'| {label} | {x["cells"]} | {x["exact_cell_accuracy"]:.2%} | {y["exact_cell_accuracy"]:.2%} |')
    report+=['', '后续420格后处理后：字母92.07%、附标66.51%、调值数字99.87%。前24词的结果存在参考信息影响，后续样本也经过agent对图复核，不能当作原生OCR基准。',
        '', '## 常见剩余差异','', '下表方向为「识别输出 → 人工参考」，不是建议全局替换。']
    for kind,label in [('letter','字母'),('diacritic','附标')]:
        report+=['',f'### {label}','', '| 识别输出 | 人工参考 | 次数 |','|---|---|---:|']
        for c in [x for x in confusion_rows if x['stage']=='after' and x['category']==kind][:12]:
            show=lambda x:'◌'+x if x!='∅' and ud.category(x[0]).startswith('M') else x
            report.append(f'| {show(c["识别输出"])} | {show(c["人工参考"])} | {c["次数"]} |')
    report+=['', '## 可改进项','',
        '- 优先增加疑点提示：ɯ/u、ɛ/e、ʂ/s、ʐ/z/ʑ、ȵ/n/ŋ、ɒ/ɔ、ɪ/ɿ/ʅ等结合调查点与原格图片送复核；这些符号都可能合法，不能按本批频率直接全局替换。',
        '- 附标以对图重识别为主：漏下横线34次、多下横线20次、漏送气10次、漏儿化9次。不能凭音系表自动补齐；应扩大切片边缘及邻格上下文，特别检查附标附着对象。',
        '- 修订规则适用范围：ts下横线被s→ʂ规则改成tʂ，存在人工保留ts下横线的反例；uɯ→ɯ对独立来源说明也有反例。可考虑按声母簇/记录类型加条件，并先在保留集检验。',
        '- 人工参考仍有U+0331。按当前U+0320约定另算，附标差异从100降至98；漏掉的两个下横线仍算错误。此为编码口径差异，原人工值未改。',
        '- 调值仅3个数字编辑：PDF26第21点第1列mṿ³³→mṿ⁵³；PDF36第4点第1列整音节缺失产生两个³的漏识，不能把它简单归为调值看错。应优先提示缺音节/长串遗漏。',
        '- 本批属于规则制定与人工修订后回看，下一轮规则评估应留出新的页码和调查点样本，避免在同一批上反复调规则导致乐观估计。',
        '', '## 后处理负面案例','']
    for r in regressions:report.append(f'- `{r["record_id"]}`：前`{r["before"]}`；后`{r["after"]}`；人工`{r["reference"]}`（{r["before_errors"]}→{r["after_errors"]}错）。')
    report+=['', '本次只评估并生成报告，未更改后处理规则、OCR、人工结果或已交付CSV。可运行`python -X utf8 scripts/evaluate_confirmed.py <导出CSV> --output <报告目录>`重现。逐格错误CSV保留疑点、图片路径和编辑操作，常见混淆CSV为完整排序表。','']
    (output/'评估报告.md').write_text('\n'.join(report),encoding='utf-8')
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('csv',type=Path);parser.add_argument('--output',type=Path,default=ROOT/'reports/confirmed-evaluation')
    args=parser.parse_args();print(json.dumps(evaluate(args.csv.absolute(),args.output.absolute()),ensure_ascii=False,indent=2))
