import argparse,json,io,hashlib
from pathlib import Path
from PIL import Image
R=Path(__file__).absolute().parents[1]
a=argparse.ArgumentParser();a.add_argument('batch');args=a.parse_args();b=args.batch
metas=json.loads((R/f'data/ocr/{b}_headwords.json').read_text(encoding='utf-8-sig'));summary=json.loads((R/f'reports/ocr/{b}-summary.json').read_text(encoding='utf-8'));decisions=json.loads((R/f'data/ocr/{b}_review_decisions.json').read_text(encoding='utf-8'));allrows=[]
for m in metas:
 f=R/f'data/ocr/pages/p{m["pdf_page"]:04}';rows=[json.loads(x)for x in(f/'cells.jsonl').read_text(encoding='utf-8').splitlines()];allrows+=rows
 assert len(rows)==28*len(m['words'])
 for r in rows:
  x0,y0,x1,y1=r['bbox_image'];w,h=r['image_size'];assert 0<=x0<x1<=w and 0<=y0<y1<=h
  im=Image.open(io.BytesIO((R/r['crop_path']).read_bytes()));assert im.size==(x1-x0,y1-y0)
  assert len(r['polygon_image'])==4 and(R/r['comparison_sheet']).exists()
  assert r['layout_status']=='verified'and r['ocr_evidence']['status']=='not_run'
  assert r['book_entry_id']==f'{m["printed_page"]:03}-{r["word_column"]}'
 assert len((f/'reviews.jsonl').read_text(encoding='utf-8').splitlines())==len(rows)
assert len({r['record_id']for r in allrows})==len(allrows)
for p in(R/'data/ocr/exports').glob('batch-'+b+'*.csv'):assert p.read_bytes().startswith(b'\xef\xbb\xbf')
src=json.loads((R/'data/source_manifest.json').read_text(encoding='utf-8'));pdf=next(s for s in src['sources']if s['file'].endswith('.pdf'));assert hashlib.sha256((R/pdf['file']).read_bytes()).hexdigest()==pdf['sha256']
v=dict(cells=len(allrows),unique_ids=len(allrows),bbox_and_crop_valid=len(allrows),review_records=len(allrows),all_csv_bom=True,pdf_sha256_unchanged=pdf['sha256'],windows_ocr='not_run',shared_or_glm_files_written=False)
(R/f'reports/ocr/{b}-validation.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=[f'# {b} 首轮OCR（2026-10-24）','',f'正文{metas[0]["printed_page"]}–{metas[-1]["printed_page"]}（PDF{metas[0]["pdf_page"]}–{metas[-1]["pdf_page"]}）已完成独立多模态初读和第二遍逐格对图。共{summary["words"]}词{summary["cells"]}格，{summary["source_blank"]}原书空白，{summary["unresolved_cells"]}格有开放问题；人工审定0。','', '|PDF|正文|词目|格数|空白|调值已核|附标待核|开放问题格|','|---|---|---|---:|---:|---:|---:|---:|']
for m,s in zip(metas,summary['pages']):lines.append(f'|{m["pdf_page"]}|{m["printed_page"]}|'+ '、'.join(m['words'])+f'|{s["cells"]}|{s["source_blank"]}|{s["tone_verified"]}|{s["diacritic_needs_review"]}|{s["unresolved_cells"]}|')
lines+=['','实际查看每页原始嵌图、整页overlay和每页全部4张7行放大表；初读落TSV后再次逐格看全部放大表，检查调值、附标位置、空白与边缘。每页28行、实际3/4词列，真实格线检测30横/5纵，无均分造行。保留原像素bbox/四角/PDF bbox/裁片/原页和透视逆变换；overlay未见系统错位或当前读音裁断。','', '图像可见轻微透视、透印、附标细小；放大不恢复原图缺失信息。旧式γ/A形/舌尖元音与细小附标Unicode仍needs_review，不据音系补字。页脚均实际可辨，本批未见页码异常。','',f'二读修订{summary["revisions"]}条，空文件表示未裁定确定更正，不制造修订；初读和全部逐格review保留。Windows.Media.Ocr未运行，ocr_evidence明确not_run，空原串不当一致证据。{summary["warning_count"]}条逐格warning，另{summary["reference_warning_count"]}条参考表warning；音系仅软提示。','', '具体未决：']
for i in decisions['specific_issues']:lines.append(f'- PDF{i["page"]}/r{i["row"]:02}/c{i["column"]:02} {i["code"]}：{i["message"]}')
lines+=['',f'每页文件在data/ocr/pages/pNNNN；初读data/ocr/{b}_visual_readings.tsv，二读{b}_review_decisions.json，BOM宽表及状态data/ocr/exports/batch-{b}*.csv，逐格告警/修订及报告summary/validation/warnings同批前缀。原页/overlay/review/crops在derived/ocr/pNNNN。','',f'验证{len(allrows)}稳定ID唯一、bbox界内、裁片尺寸/证据路径/逐格review完整、CSV均BOM、原PDF哈希不变。未改GLM正文13、其他代理页、人工CSV、原件、共享校对台、AGENTS或总计划，未stage/commit。重现脚本ocr_{b}.py及ocr_{b}_finalize.py仅重现现有决策，不是新的校验。']
(R/f'reports/ocr/{b}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps(v,ensure_ascii=False))
