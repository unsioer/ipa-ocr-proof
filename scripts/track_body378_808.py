# -*- coding: utf-8 -*-
"""Single-coordinator queue and verified checkpoints; does not touch shared proof state."""
import argparse, collections, csv, hashlib, io, json, os, time, unicodedata
from contextlib import contextmanager
from datetime import datetime, timezone, timedelta
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).absolute().parents[1]
RUN=ROOT/'data/ocr/runs/body378-808'
CACHE={}

@contextmanager
def queue_lock():
    lock=RUN/'queue.lock'
    for attempt in range(300):
        try:
            fd=os.open(str(lock),os.O_CREAT|os.O_EXCL|os.O_WRONLY)
            os.write(fd,str(os.getpid()).encode('ascii'));os.close(fd);break
        except FileExistsError: time.sleep(.1)
    else: raise RuntimeError('Queue lock busy; do not delete an active lock')
    try: yield
    finally: lock.unlink()

def now(): return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
def jl(path): return [json.loads(s) for s in path.read_text(encoding='utf-8-sig').splitlines() if s.strip()]
def atomic(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.coordinator.tmp')
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    os.replace(tmp,path)
def initialize():
    path=RUN/'queue.json'
    if path.exists(): return json.loads(path.read_text(encoding='utf-8'))
    q=dict(scope='body378-808',created_at=now(),excluded_pdf_pages=[36],policy='Only coordinator edits queue; lanes own disjoint pages; no shared proof/manual/source writes.',chunks=[])
    for lo in range(378,809,4):
        hi=min(lo+3,808)
        q['chunks'].append(dict(batch=f'D{lo:03}_{hi:03}',body_first=lo,body_last=hi,pdf_first=lo+23,pdf_last=hi+23,owner=None,state='queued'))
    atomic(path,q); return q
def validate_page(page):
    f=ROOT/f'data/ocr/pages/p{page:04}'
    m=json.loads((f/'manifest.json').read_text(encoding='utf-8-sig'))
    if m.get('stage')!='agent_reviewed_with_open_issues': return None,[]
    rows=jl(f/'cells.jsonl'); reviews=jl(f/'reviews.jsonl'); changes=jl(f/'revisions.jsonl')
    signature=hashlib.sha256(b''.join((f/name).read_bytes() for name in ['manifest.json','cells.jsonl','reviews.jsonl','revisions.jsonl'])).hexdigest()
    cached=CACHE.get(str(page))
    if cached and cached['signature']==signature: return cached['summary'],rows
    assert m['pdf_page']==page and m['printed_page']==page-23
    assert len(rows)==m['cell_count']==28*len(m['words'])==len(reviews)
    assert {r['record_id'] for r in rows}=={r['record_id'] for r in reviews}
    assert len({r['record_id'] for r in rows})==len(rows)
    image_sizes={}
    note_reviews={r['record_id']:r for r in reviews} if page==399 else {}
    note_initial={r['record_id']:r for r in jl(f/'cells_initial.jsonl')} if page==399 else {}
    for r in rows:
        assert r['pdf_page']==page and r['printed_page']==page-23
        note_cell=page==399 and r['word_column'] in [3,4]
        if note_cell:
            assert r['dialect_id'] is None and r.get('dialect_name') is None
            assert r.get('dialect_association_status')=='not_asserted_source_position_only'
            assert r.get('record_type') in ['source_note','labelled_statement','source_blank']
            row_number=int(r['source_row_number'])
            assert not any(isinstance(i,dict) and i.get('origin')=='phonology_reference_check' for i in r.get('issues',[]))
            for companion in [note_reviews[r['record_id']],note_initial[r['record_id']]]:
                assert companion.get('dialect_id') is None and companion.get('dialect_name') is None
                assert companion.get('source_row_number')==r['source_row_number']
                assert companion.get('dialect_association_status')=='not_asserted_source_position_only'
        else: row_number=int(r['dialect_id'])
        assert r['record_id']==f"yndy2016-p{page:04}-t01-r{row_number:02}-c{r['word_column']:02}"
        assert r['book_entry_id']==f"{page-23:03}-{r['word_column']}"
        assert r['headword_raw']==m['words'][r['word_column']-1]
        assert r['reviewer'].startswith('agent:')
        if r['layout_status']=='needs_review':
            assert r.get('layout_geometry_status')=='visible_scan_edge; printed_boundary_unavailable'
            assert 'source_outer_border_clipped_or_uncertain' in m.get('quality_flags',[])
            assert r['status']=='needs_review'
        else: assert r['layout_status']=='verified'
        assert r['review_scope'] and (ROOT/r['comparison_sheet']).is_file()
        assert all(r[s] in {'verified','needs_review','unreadable','not_applicable','unreviewed'} for s in ['text_status','tone_status','diacritic_status'])
        assert isinstance(r['agent_candidate'],str) and 'agent_visual_initial' in r['ocr_raw_by_method']
        assert r['blank_status']==('not_blank' if r['agent_candidate'] else 'source_blank_agent_checked')
        w,h=r['image_size'];x0,y0,x1,y1=r['bbox_image']
        assert 0<=x0<x1<=w and 0<=y0<y1<=h
        if r.get('source_polygon_clipped'):
            assert 3<=len(r['polygon_image'])<=8
            assert r.get('layout_geometry_status') in {'clipped_to_visible_scan; outer_boundary_uncertain','visible_scan_edge; printed_boundary_unavailable'}
            if r['layout_geometry_status']=='clipped_to_visible_scan; outer_boundary_uncertain':
                assert len(r['polygon_image_unclipped'])==4
            else:
                assert r['layout_status']=='needs_review'
                if 'polygon_image_unclipped' in r: assert len(r['polygon_image_unclipped'])==4
        else: assert len(r['polygon_image'])==4
        assert all(x0<=x<=x1 and y0<=y<=y1 for x,y in r['polygon_image'])
        if r['page_image'] not in image_sizes:
            with Image.open(io.BytesIO((ROOT/r['page_image']).read_bytes())) as im: image_sizes[r['page_image']]=list(im.size)
        assert image_sizes[r['page_image']]==[w,h]
        with Image.open(io.BytesIO((ROOT/r['crop_path']).read_bytes())) as im: assert im.size==(x1-x0,y1-y0)
    assert {r['dialect_id'] for r in rows if r['dialect_id'] is not None}=={f'{n:02}' for n in range(1,29)}
    actual=dict(cells=len(rows),words=len(m['words']),source_blank=sum(not r['agent_candidate'] for r in rows),unresolved_cells=sum(r.get('status')=='needs_review' for r in rows),diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in rows),layout_needs_review_cells=sum(r['layout_status']=='needs_review' for r in rows),revisions=len(changes))
    for k in ['cells','source_blank','unresolved_cells','diacritic_needs_review']: assert m['summary'][k]==actual[k],(page,k)
    summary=dict(pdf_page=page,printed_page=page-23,**actual)
    CACHE[str(page)]=dict(signature=signature,summary=summary)
    return summary,rows
def refresh(q):
    global CACHE
    cache_path=RUN/'validation_cache.json'
    if cache_path.exists(): CACHE=json.loads(cache_path.read_text(encoding='utf-8'))
    done=[]; errors=[]; records=[]
    for chunk in q['chunks']:
        pages=[]
        if not chunk['owner']: continue
        for n in range(chunk['pdf_first'],chunk['pdf_last']+1):
            f=ROOT/f'data/ocr/pages/p{n:04}/manifest.json'
            if not f.exists(): continue
            try:
                p,rs=validate_page(n)
                if p is not None: done.append(p);records.extend(rs);pages.append(n)
            except (OSError,ValueError,TypeError,KeyError,AssertionError) as e: errors.append(dict(pdf_page=n,error=repr(e)))
        chunk['validated_pdf_pages']=pages
        if len(pages)==chunk['pdf_last']-chunk['pdf_first']+1: chunk['state']='validated'
    ids=[r['record_id'] for r in records]; assert len(ids)==len(set(ids))
    # Derived metadata only: retain the worker source files and original IPA.
    overrides=[]
    for r in records:
        chars=[c for c in r['agent_candidate'] if c!='ç' and not unicodedata.combining(c)
               and any(unicodedata.combining(n) for n in unicodedata.normalize('NFD',c))]
        explicit_marks=[i['code'] for i in r.get('issues',[]) if isinstance(i,dict) and i.get('code')=='SOURCE_LOWER_MARK_ENCODING']
        if (chars or explicit_marks) and r['diacritic_status']=='not_applicable':
            override=dict(record_id=r['record_id'],field='diacritic_status',old='not_applicable',new='needs_review',
                          code='SOURCE_DIACRITIC_ISSUE_STATUS_REVIEW' if explicit_marks else 'PRECOMPOSED_DIACRITIC_STATUS_REVIEW',precomposed_chars=chars,
                          source_issue_codes=explicit_marks,
                          reason='来源review已记下附标疑点；程序同步待核状态，不改IPA、不新增目视校验。' if explicit_marks else '预组合字符含附标；程序提示待核，不修改IPA，不宣称新增目视校验。',
                          candidate_sha256=hashlib.sha256(r['agent_candidate'].encode('utf-8')).hexdigest())
            overrides.append(override)
            r['source_review_status']={k:r.get(k) for k in ['diacritic_status','status','transcription_diplomatic']}
            r['diacritic_status']='needs_review';r['status']='needs_review';r['transcription_diplomatic']=None
            r['issues']=list(r.get('issues',[]))+[dict(code=override['code'],message=override['reason'],origin='pipeline_metadata_status_check')]
            r['pipeline_metadata_override']=override
    with (RUN/'metadata-status-overrides.jsonl').open('w',encoding='utf-8') as out:
        for item in overrides: out.write(json.dumps(item,ensure_ascii=False)+'\n')
    with queue_lock():
        latest=json.loads((RUN/'queue.json').read_text(encoding='utf-8'))
        by_batch={c['batch']:c for c in q['chunks']}
        for c in latest['chunks']:
            inspected=by_batch[c['batch']]
            if c['owner']==inspected['owner']:
                c['validated_pdf_pages']=inspected.get('validated_pdf_pages',[])
                if inspected['state']=='validated': c['state']='validated'
        q=latest;q['updated_at']=now();atomic(RUN/'queue.json',q)
    body_done={p['printed_page'] for p in done};contiguous=377
    while contiguous+1 in body_done: contiguous+=1
    summary=dict(updated_at=now(),target_body_pages=431,validated_pages=len(done),remaining_pages=431-len(done),contiguous_body_last=contiguous,cells=len(records),words=sum(p['words'] for p in done),source_blank=sum(p['source_blank'] for p in done),unresolved_cells=sum(r.get('status')=='needs_review' for r in records),diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in records),metadata_status_overrides=len(overrides),page_summaries_basis='unaltered_worker_sources; aggregate counts include separate metadata-status-overrides',revisions=sum(p['revisions'] for p in done),human_verified=0,pages=done,incomplete_or_invalid=errors)
    summary.update(lexical_entries=len({r['book_entry_id'] for r in records if r['dialect_id'] is not None}),
                   layout_needs_review_cells=sum(r['layout_status']=='needs_review' for r in records),
                   source_statement_columns=len({r['book_entry_id'] for r in records if r['dialect_id'] is None}),
                   source_statement_cells=sum(r['dialect_id'] is None for r in records))
    atomic(RUN/'progress.json',summary)
    atomic(cache_path,CACHE)
    with (RUN/'cells.jsonl').open('w',encoding='utf-8') as out:
        for r in records: out.write(json.dumps(r,ensure_ascii=False)+'\n')
    names={r['dialect_id']:r['dialect_name'] for r in records if r['dialect_id'] is not None};dids=sorted(names);wide=collections.OrderedDict()
    for r in records:
        if r['dialect_id'] is None: continue
        word=wide.setdefault(r['book_entry_id'],{'编号':r['book_entry_id'],'词汇':r['headword_raw']});word[r['dialect_id']]=r['agent_candidate']
    with (RUN/'candidates.csv').open('w',encoding='utf-8-sig',newline='') as out:
        writer=csv.writer(out);writer.writerow(['编号','词汇']+[names[d] for d in dids])
        for word in wide.values(): writer.writerow([word['编号'],word['词汇']]+[word[d] for d in dids])
    with (RUN/'source-statements.csv').open('w',encoding='utf-8-sig',newline='') as out:
        fields=['record_id','book_entry_id','pdf_page','printed_page','headword_raw','source_row_number','word_column','record_type','agent_candidate','dialect_association_status','crop_path']
        writer=csv.DictWriter(out,fieldnames=fields,extrasaction='ignore');writer.writeheader()
        writer.writerows(r for r in records if r['dialect_id'] is None)
    text=f"# 正文378–808页渐进OCR进度\n\n更新：{summary['updated_at']}。已验证交付 {len(done)}/431 页、{summary['words']}个词目/说明栏、{len(records)}格；剩余{summary['remaining_pages']}页。普通词目{summary['lexical_entries']}项，独立说明栏{summary['source_statement_columns']}项。人工审定0格。\n\n本文件仅按实际逐页产物统计，不将排队/在做页面标为完成。正文13/PDF36归GLM，本流水线不触碰；人工CSV、原件、共享校对台与全书计划不改。原始页数据仍在data/ocr/pages/pNNNN。\n\n|批次|正文页|代理|状态|已验证PDF页|\n|---|---|---|---|---|\n"
    for c in q['chunks']: text+=f"|{c['batch']}|{c['body_first']}–{c['body_last']}|{c['owner'] or ''}|{c['state']}|{','.join(map(str,c.get('validated_pdf_pages',[])))}|\n"
    (RUN/'PROGRESS.md').write_text(text,encoding='utf-8')
    print(json.dumps({k:v for k,v in summary.items() if k not in ['pages']},ensure_ascii=False))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--claim',nargs=2,metavar=('BATCH','LANE'));ap.add_argument('--claim-next');ap.add_argument('--chunks',type=int,default=3);ap.add_argument('--claim-only',action='store_true');a=ap.parse_args();q=initialize()
    if a.claim:
        batch,lane=a.claim
        with queue_lock():
            q=json.loads((RUN/'queue.json').read_text(encoding='utf-8'));c=next(c for c in q['chunks'] if c['batch']==batch)
            if c['owner'] and c['owner']!=lane: raise ValueError('already owned')
            c.update(owner=lane,state='in_progress',claimed_at=now());atomic(RUN/'queue.json',q)
    if a.claim_next:
        assert a.chunks>0
        with queue_lock():
            q=json.loads((RUN/'queue.json').read_text(encoding='utf-8'))
            selected=[c for c in q['chunks'] if not c['owner']][:a.chunks]
            for c in selected: c.update(owner=a.claim_next,state='in_progress',claimed_at=now())
            atomic(RUN/'queue.json',q)
        print(json.dumps(dict(assigned=selected),ensure_ascii=False))
    if a.claim_only: return
    refresh(q)
if __name__=='__main__':main()
