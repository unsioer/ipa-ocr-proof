"""Read-only output audit for delegated body pages 14--20; excludes PDF36."""
import collections, csv, hashlib, io, json
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).absolute().parents[1]

def audit():
    pages=[]; all_ids=set(); all_keys=set()
    for page in range(37,44):
        folder=ROOT/f'data/ocr/pages/p{page:04}'
        manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8-sig'))
        rows=[json.loads(s) for s in (folder/'cells.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
        assert manifest['pdf_page']==page and manifest['printed_page']==page-23
        assert len(rows)==28*len(manifest['words'])
        assert {r['dialect_id'] for r in rows}=={f'{n:02}' for n in range(1,29)}
        for r in rows:
            rid=r['record_id']; key=(r['book_entry_id'],r['dialect_id'])
            assert rid not in all_ids and key not in all_keys
            all_ids.add(rid);all_keys.add(key)
            assert r['pdf_page']==page and r['printed_page']==page-23
            assert r['book_entry_id']==f"{page-23:03}-{r['word_column']}"
            assert r['headword_raw']==manifest['words'][r['word_column']-1]
            assert r['layout_status']=='verified'
            assert r['reviewer'].startswith('agent:')
            assert r.get('review_scope') and r.get('comparison_sheet')
            assert (ROOT/r['comparison_sheet']).is_file()
            w,h=r['image_size'];x0,y0,x1,y1=r['bbox_image']
            assert 0<=x0<x1<=w and 0<=y0<y1<=h
            assert len(r['polygon_image'])==4
            assert all(x0<=x<=x1 and y0<=y<=y1 for x,y in r['polygon_image'])
            with Image.open(io.BytesIO((ROOT/r['crop_path']).read_bytes())) as im: assert im.size==(x1-x0,y1-y0)
            with Image.open(io.BytesIO((ROOT/r['page_image']).read_bytes())) as im: assert im.size==(w,h)
            assert isinstance(r['agent_candidate'],str)
            assert r['blank_status']=='source_blank_agent_checked' if r['agent_candidate']=='' else r['blank_status']=='not_blank'
            assert 'agent_visual_initial' in r['ocr_raw_by_method']
            assert all(r[s] in {'verified','needs_review','unreadable','not_applicable','unreviewed'} for s in ('text_status','tone_status','diacritic_status'))
        pages.append(dict(pdf_page=page,printed_page=page-23,words=len(manifest['words']),cells=len(rows),source_blank=sum(not r['agent_candidate'] for r in rows),open_issues=sum(r.get('status')=='needs_review' for r in rows),warning_cells=sum(bool(r['issues']) for r in rows),diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in rows),manifest_sha256=hashlib.sha256((folder/'manifest.json').read_bytes()).hexdigest()))
    exports=sorted((ROOT/'data/ocr/exports').glob('batch-B002[ABC]*.csv'))
    assert len(exports)>=3
    for p in exports:
        assert p.read_bytes().startswith(b'\xef\xbb\xbf'),p
        with p.open(encoding='utf-8-sig',newline='') as f: assert len(list(csv.reader(f)))>1
    return dict(pdf_pages=list(range(37,44)),excluded_pdf_pages=[36],pages=pages,cells=len(all_ids),words=len({key[0] for key in all_keys}),csv_bom_verified=[p.relative_to(ROOT).as_posix() for p in exports],human_verified=0)

if __name__=='__main__':
    result=audit()
    output=ROOT/'reports/ocr/B002-delegated-validation.json'
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
