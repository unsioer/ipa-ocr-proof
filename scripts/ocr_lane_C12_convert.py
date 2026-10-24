# coding: utf-8
import json,csv,shutil,collections
from pathlib import Path
from finalize_lane_A import read_jsonl,write_jsonl,write_csv
root=Path(__file__).absolute().parents[1];data=root/'data/ocr';b='C373_376';page=data/'pages/p0399';archive=data/f'{b}_pre_semantic_conversion';archive.mkdir(exist_ok=True)
paths=list(page.glob('*.*'))+list((data/'exports').glob(f'batch-{b}*'))+[data/f'{b}_warnings.jsonl',root/f'reports/ocr/{b}-summary.json']
for p in paths:
 target=archive/(('p0399-' if p.parent==page else '')+p.name)
 if not target.exists():shutil.copyfile(p,target)
rows=read_jsonl(page/'cells.jsonl');special={r['record_id'] for r in rows if r['word_column']>=3}
issue=dict(code='SOURCE_POSITION_ONLY',message='此来源格为汉字地名/方言标签说明；只保留来源行，不断言该行调查点归属。')
def mutate(r):
 rid=r['record_id']
 if rid not in special:return r
 row=int(rid.split('-r')[1][:2]);val=next(x for x in rows if x['record_id']==rid)['agent_candidate']
 r.update(dialect_id=None,dialect_name=None,source_row_number=row,dialect_association_status='not_asserted_source_position_only',record_type=('labelled_statement' if rid.endswith('c04') else 'source_note') if val else 'source_blank')
 if 'issues' in r:
  r['issues']=[i for i in r['issues'] if i.get('origin')!='phonology_reference_check' and i['code']!='SOURCE_POSITION_ONLY']
  if val:r['issues'].append(issue.copy())
 if 'agent_candidate' in r:
  r.update(text_status='needs_review' if val else 'verified',status='needs_review' if val else 'agent_checked',transcription_diplomatic=None if val else '')
 return r
for name in ['cells_initial.jsonl','cells.jsonl','reviews.jsonl','revisions.jsonl']:
 rr=read_jsonl(page/name);write_jsonl(page/name,[mutate(r) for r in rr])
rows=read_jsonl(page/'cells.jsonl');mapping={r['record_id']:r for r in rows}
# Keep source annotations explicit, independently of provisional circumflex encoding.
for n in [396]:
 pp=data/f'pages/p{n:04}';rr=read_jsonl(pp/'cells.jsonl')
 for r in rr:
  if any(i['code']=='SOURCE_OVERARC' for i in r['issues']):r['source_annotations']=[dict(type='over_arc',encoding_status='needs_review',note='上弧可见；原候选帽形不等于Unicode裁决')];r['diacritic_status']='needs_review'
 write_jsonl(pp/'cells.jsonl',rr)
warnings=[];allcells=[];summaries=[]
for n in range(396,400):
 pp=data/f'pages/p{n:04}';rr=read_jsonl(pp/'cells.jsonl');allcells+=rr
 ww=read_jsonl(pp/'warnings.jsonl');ww=[w for w in ww if w['record_id'] not in special or w.get('origin')!='phonology_reference_check' and w['code'] not in {'UNRESOLVED_SYLLABLE','RHYME_NOT_IN_DIALECT','NO_LOCAL_ANALYSIS','DIACRITIC_REFERENCE_MISMATCH','ONSET_NOT_IN_DIALECT','REFERENCE_EXTENSION'}]
 for w in ww:
  if w['record_id'] in special:w.update(dialect_id=None,dialect_name=None,source_row_number=mapping[w['record_id']]['source_row_number'])
 if n==399:
  for r in rr:
   if r['record_id'] in special and r['agent_candidate']:ww.append(dict(record_id=r['record_id'],book_entry_id=r['book_entry_id'],dialect_id=None,dialect_name=None,source_row_number=r['source_row_number'],raw=r['agent_candidate'],**issue))
 write_jsonl(pp/'warnings.jsonl',ww);warnings+=ww
 m=json.loads((pp/'manifest.json').read_text(encoding='utf-8'));s=m['summary'];s.update(source_blank=sum(not r['agent_candidate'] for r in rr),tone_verified=sum(r['tone_status']=='verified' for r in rr),diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in rr),unresolved_cells=sum(r['status']=='needs_review' for r in rr))
 if n==399:m['column_semantics']={'1':'dialect_reading','2':'dialect_reading','3':'source_note_position_only','4':'labelled_statement_position_only'};s['source_statement_grids']=56;s['source_statements_nonempty']=sum(bool(r['agent_candidate']) for r in rr if r['word_column']>=3)
 (pp/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');summaries.append(s)
 if n==399:
  with (pp/'headwords.csv').open(encoding='utf-8-sig',newline='') as f:heads=list(csv.DictReader(f))
  for h in heads:h['record_type']='source_note' if h['word_column']=='3' else 'labelled_statement' if h['word_column']=='4' else 'dialect_reading'
  write_csv(pp/'headwords.csv',heads,list(heads[0]))
write_jsonl(data/f'{b}_warnings.jsonl',warnings)
export=data/'exports';wide=export/f'batch-{b}.csv'
with wide.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;ww=list(reader)
write_csv(wide,[w for w in ww if w['编号'] not in ['376-3','376-4']],fields)
fields=['record_id','book_entry_id','headword_raw','dialect_id','dialect_name','source_row_number','dialect_association_status','record_type','pdf_page','agent_candidate','layout_status','text_status','diacritic_status','tone_status','blank_status','status','issues','crop_path']
write_csv(export/f'batch-{b}-status.csv',allcells,fields)
write_csv(export/f'batch-{b}-source-statements.csv',[r for r in rows if r['word_column']>=3],fields)
summarypath=root/f'reports/ocr/{b}-summary.json';s=json.loads(summarypath.read_text(encoding='utf-8'));s.update(pages=summaries,unresolved_cells=sum(p['unresolved_cells'] for p in summaries),warning_count=len(warnings),warning_codes=dict(collections.Counter(w['code'] for w in warnings)),ordinary_words=13,source_statement_columns=2)
summarypath.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(root/f'reports/ocr/{b}-warnings.log').write_text(''.join(f"WARNING {w['record_id']} {w['code']} {w['message']} raw={w['raw']!r}\n" for w in warnings),encoding='utf-8')
(archive/'conversion.json').write_text(json.dumps(dict(operation='Source-position-only semantic projection; source strings and geometry unchanged',affected_grids=56,nonempty=sum(bool(r['agent_candidate']) for r in rows if r['word_column']>=3),source_rows='Original record_id rXX retained',pre_projection_files_preserved=True),ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(s,ensure_ascii=False))

