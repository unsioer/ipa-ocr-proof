# -*- coding:utf-8 -*-
from pathlib import Path
import json,csv
root=Path('.');folder=root/'data/ocr/pages/p0830'
def read(p):return [json.loads(l) for l in p.read_text(encoding='utf8').splitlines() if l]
def write(p,rows):p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf8')
cells=read(folder/'cells.jsonl');reviews=read(folder/'reviews.jsonl')
for rows in [cells,reviews]:
 for r in rows:
  if r['record_id'].endswith('c04'):
   r['layout_status']='needs_review';r['layout_geometry_status']='visible_scan_edge; printed_boundary_unavailable'
   if 'status' in r:r['status']='needs_review'
write(folder/'cells.jsonl',cells);write(folder/'reviews.jsonl',reviews)
m=json.loads((folder/'manifest.json').read_text(encoding='utf8'))
m['quality_flags']=['source_outer_border_clipped_or_uncertain']
m['layout_geometry_status']='visible_scan_edge; printed_boundary_unavailable'
m['layout']['right_boundary_status']='visible_scan_edge; printed_boundary_unavailable'
m['layout_review']['result']='28行及4列已核；右列外框在扫描域外或不可见，只保存可见扫描域，28格layout needs_review，不推断域外内容。'
m['summary']['layout_verified']=84;m['summary']['layout_needs_review']=28
(folder/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=root/'reports/ocr/D806_808-summary.json';s=json.loads(p.read_text(encoding='utf8'));s['pages'][1]=m['summary'];p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=root/'data/ocr/exports/batch-D806_808-status.csv'
with p.open(encoding='utf-8-sig',newline='') as f:rd=csv.DictReader(f);fields=rd.fieldnames;rows=list(rd)
for r in rows:
 if r['pdf_page']=='830' and r['record_id'].endswith('c04'):r['layout_status']='needs_review'
with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
(root/'reports/ocr/D806_808.md').write_text('''# D806_808 首轮交付
- 正文806–808 / PDF829–831；10词280格，原书空白32格，未决180格，人工审定0。
- 实际核3张原嵌图、3张overlay、全部12张七行片；初读TSV落盘后全片二读，3张页头放大；二读3条补附标更正留历史。
- PDF830右外框裁出或不可见，右列28格layout needs_review；仅以可见扫描边缘定位，未外推原书框。当前可见文字未见明显裁断，但不推断域外内容。28行横线与列关联已核。
- PDF829 r19c01三个u下小标具体弧/横形编码待核，原候选与局部图保留；PDF830 r01c02鼻音旧式字形待符号册。
- 语法项目括注、或、多读分号全部保留；PDF831 r01c01被动态注原样，PDF830 r13c01末b后直接44不补元音，213照录。
- Windows OCR未运行，空OCR非空格证据；BOM CSV齐全。原件、人工CSV、共享网页/计划/Git未改。
''',encoding='utf8')
print('D806_808 ready',len(cells))
