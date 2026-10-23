"""Boundary validation for source preservation, CSV roundtrip and pilot provenance."""
import csv, json, hashlib
from pathlib import Path
import openpyxl
from audit_sources import ROOT, DATA, sha

def main():
    manifest=json.loads((DATA/'source_manifest.json').read_text(encoding='utf-8'))
    for s in manifest['sources']:
        p=ROOT/s['file'];assert p.stat().st_size==s['bytes'];assert sha(p)==s['sha256'],p
    wb=openpyxl.load_workbook(next(ROOT.glob('*.xlsx')),data_only=False)
    for s in manifest['excel_sheets']:
        p=ROOT/s['csv'];assert sha(p)==s['sha256'];assert p.read_bytes().startswith(b'\xef\xbb\xbf')
        with p.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.reader(f))
        assert rows==[['' if c.value is None else str(c.value) for c in row] for row in wb[s['sheet']]]
    for p in DATA.rglob('*.csv'):assert p.read_bytes().startswith(b'\xef\xbb\xbf'),p
    pages=list(csv.DictReader((DATA/'pages.csv').open(encoding='utf-8-sig',newline='')))
    assert [int(r['pdf_page']) for r in pages]==list(range(1,840))
    assert sum(bool(r['printed_page']) for r in pages)==826
    for r in pages:
        assert (ROOT/r['contact_sheet']).is_file();assert (ROOT/r['footer_sheet']).is_file()
    cells=[json.loads(l) for l in (DATA/'cells.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(cells)==672 and len({r['record_id'] for r in cells})==672
    coords=set()
    for r in cells:
        coords.add(r['excel_cell']);assert r['excel_raw']==(wb['词汇表'][r['excel_cell']].value or '')
        assert (ROOT/r['crop_path']).is_file() and (ROOT/r['comparison_sheet']).is_file()
        assert r['ocr_raw'] is not None
        x0,y0,x1,y1=r['bbox_pdf'];assert 0<=x0<x1<=612 and 0<=y0<y1<=792
        if r['status']=='verified':
            assert r['transcription_diplomatic'] is not None
            assert all(r[k] in ['verified','not_applicable'] for k in ['layout_status','text_status','diacritic_status','tone_status'])
        else:assert r['transcription_diplomatic'] is None
    assert len(coords)==672
    assert sum(r['blank_status']=='source_blank_agent_checked' for r in cells)==49
    for coord in ['T6','B8','W10','W11','X11','P12','AA18']:
        r=next(r for r in cells if r['excel_cell']==coord);assert '?' in r['excel_raw'];assert r['status']=='needs_review'
    assert sum(r['status']=='verified' and bool(r['excel_raw']) for r in cells)==236
    assert sum(r['status']=='needs_review' for r in cells)==387
    working=list(csv.reader((DATA/'excel_csv/词汇表.csv').open(encoding='utf-8-sig',newline='')))
    assert working[0][:2]==['编号','词汇']
    mapping={c['headword_raw']:c['book_entry_id'] for c in cells}
    assert all(row[0]==mapping[row[1]] for row in working[1:])
    result={'validation':'passed','source_hashes_unchanged':2,'raw_csv_sheets_roundtrip':3,'csv_encoding':'UTF-8 with BOM','pages':839,'pilot_cells':672,'unique_excel_coordinates':672,'source_blank':49,'verified_nonblank':236,'needs_review':387,'validation_scope':'structural and source-preservation checks; not an independent second visual review'}
    (ROOT/'reports/validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
