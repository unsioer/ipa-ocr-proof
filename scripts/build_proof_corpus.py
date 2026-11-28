"""Import current manual CSV without modification and combine provenance-preserving OCR records."""
import csv
import collections
import hashlib
import io
import json
import tempfile
from pathlib import Path
from PIL import Image
from finalize_ocr_batch import read_jsonl, write_jsonl
from parse_phonology import DIALECT, BOOK_ID, column_name, inventory, parse_cell
from proof_file_io import replace_proof_file

ROOT = Path(__file__).absolute().parents[1]


def digest(value):
    return hashlib.sha256(value).hexdigest()


def publish_proof_files(files):
    # Stage all outputs before replacing published files; readers never see a partial JSONL.
    with tempfile.TemporaryDirectory(dir=ROOT/'data/proof', prefix='build-') as folder:
        pending = []
        for index, (target, write) in enumerate(files):
            path = Path(folder)/str(index)
            write(path)
            pending.append((path, target))
        for path, target in pending:
            replace_proof_file(path, target)


def fingerprint(r):
    parts=[r['record_id'], r['base_value'], r['base_provenance'], r.get('bbox_image')]
    if r.get('dialect_association_status')=='not_asserted_source_position_only':
        parts.append([r.get('record_type'),r.get('source_row_number'),r['dialect_association_status']])
    return digest(json.dumps(parts, ensure_ascii=False).encode('utf-8'))


def main():
    working = ROOT/'data/excel_csv/词汇表.csv'
    before = working.read_bytes(); source_sha = digest(before)
    snapshot = ROOT/f'data/manual_snapshots/{source_sha}.csv'
    snapshot.parent.mkdir(exist_ok=True, parents=True)
    if snapshot.exists():
        assert snapshot.read_bytes() == before
    else:
        snapshot.write_bytes(before)
    rows = list(csv.reader(io.StringIO(before.decode('utf-8-sig'))))
    headers = rows[0]
    assert headers[:2] == ['编号', '词汇']
    dialects = {}
    for ci, h in enumerate(headers[2:], 2):
        match = DIALECT.match(h)
        if not match: raise ValueError(f'语言点表头缺少编号: {h}')
        did = f'{int(match.group(1)):02}'
        if did in dialects.values(): raise ValueError('重复语言点')
        dialects[ci] = did
    old = {(r['book_entry_id'], r['dialect_id']): r for r in read_jsonl(ROOT/'data/cells.jsonl')}
    history = collections.defaultdict(list)
    for e in read_jsonl(ROOT/'data/revisions.jsonl'):
        history[e['record_id']].append(dict(old_value=e.get('old_value'),new_value=e.get('new_candidate'),
            reason=e.get('note'),reviewer=e.get('reviewer'),date=e.get('date'),
            layer='历史agent局部候选；不等于当前人工值或整格审定',scope=e.get('scope')))
    rules = json.loads((ROOT/'data/phonology_rules.json').read_text(encoding='utf-8'))
    inventories, _, _ = inventory(ROOT/'data/excel_csv/音系.csv', rules)
    records, sizes, seen = [], {}, set()
    for ri, row in enumerate(rows[1:], 2):
        if not any(row): continue
        if len(row) != len(headers) or not BOOK_ID.fullmatch(row[0]): raise ValueError(f'人工CSV第{ri}行结构/编号异常')
        if row[0] in seen: raise ValueError('重复词目编号')
        seen.add(row[0])
        for ci, did in dialects.items():
            ref = old.get((row[0], did))
            if ref is None: raise ValueError(f'人工词目{row[0]}语言点{did}没有已验证扫描位置；需要先建锚点，拒绝猜测。')
            r = {k: ref[k] for k in ['record_id','book_entry_id','pdf_page','printed_page','page_series','word_column','dialect_id','bbox_pdf','bbox_image','crop_path']}
            r.update(headword_raw=row[1],dialect_name=headers[ci],page_image=f"derived/pilot/pages/p{r['pdf_page']:04}.png")
            if r['page_image'] not in sizes:
                with Image.open(io.BytesIO((ROOT/r['page_image']).read_bytes())) as im: sizes[r['page_image']] = list(im.size)
            x0,y0,x1,y1 = r['bbox_image']
            r.update(image_size=sizes[r['page_image']], polygon_image=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]],
                     geometry_kind='legacy_rectangular_bbox', base_value=row[ci], base_provenance='human_entered_unverified',
                     layout_status=ref['layout_status'], text_status='unreviewed', tone_status='unreviewed',
                     diacritic_status='unreviewed', blank_status='unknown',
                     sources=[dict(method='人工工作CSV（本次最新快照）',raw=row[ci],provenance='human_entered_unverified',
                                   path='data/excel_csv/词汇表.csv',snapshot=snapshot.relative_to(ROOT).as_posix(),
                                   snapshot_sha256=source_sha,csv_cell=f'{column_name(ci+1)}{ri}'),
                              dict(method='原始Excel录入（历史原值）',raw=ref.get('excel_raw',''),excel_cell=ref.get('excel_cell'),provenance='historical_human_entered_unverified'),
                              dict(method='首轮本机OCR（历史）',raw=ref.get('ocr_raw',''),provenance='historical_ocr'),
                              dict(method='首轮agent候选（历史，未覆盖当前人工值）',raw=ref.get('agent_candidate'),provenance='historical_agent_candidate')],
                     historical_review={k:ref.get(k) for k in ['reviewer','review_date','text_status','diacritic_status','tone_status','notes','review_scope']},
                     historical_revisions=history[ref['record_id']],
                     issues=[dict(code='MANUAL_RECHECK_DEFERRED',message='本次只导入最新人工值；按用户安排，人工既有录入的逐格复核留待以后。')])
            parsed = parse_cell(row[ci],did,inventories,rules)
            r['issues'].extend(dict(w,origin='phonology_reference_check') for w in parsed['warnings'])
            r['base_fingerprint'] = fingerprint(r); records.append(r)
    manual_count = len(records)
    imported_pages=[]
    status_overrides={}
    for path in sorted((ROOT/'data/ocr/runs').glob('body*/metadata-status-overrides.jsonl')):
        for override in read_jsonl(path):
            previous=status_overrides.get(override['record_id'])
            assert previous is None or previous==override, 'Conflicting status override sources'
            status_overrides[override['record_id']]=override
    for page_dir in sorted((ROOT/'data/ocr/pages').glob('p[0-9][0-9][0-9][0-9]')):
        page_manifest=json.loads((page_dir/'manifest.json').read_text(encoding='utf-8-sig'))
        if page_manifest.get('stage')!='agent_reviewed_with_open_issues': continue
        page=page_manifest['pdf_page']; imported_pages.append(page)
        page_history=collections.defaultdict(list)
        layout_history=collections.defaultdict(list)
        layout_path=page_dir/'layout_revisions.jsonl'
        if layout_path.exists():
            for event in read_jsonl(layout_path): layout_history[event['record_id']].append(event)
        for e in read_jsonl(ROOT/f'data/ocr/pages/p{page:04}/revisions.jsonl'):
            page_history[e['record_id']].append(dict(old_value=e['old_value'],new_value=e['new_value'],
                reason=e['reason'],reviewer=e['reviewer'],date=e['review_date'],layer='本批agent视觉候选修订；非人工审定'))
        for ref in read_jsonl(ROOT/f'data/ocr/pages/p{page:04}/cells.jsonl'):
            override=status_overrides.get(ref['record_id'])
            if override and ref['diacritic_status']==override['old'] and digest(ref['agent_candidate'].encode('utf-8'))==override['candidate_sha256']:
                ref=dict(ref,source_review_status={k:ref.get(k) for k in ['diacritic_status','status','transcription_diplomatic']},
                         diacritic_status=override['new'],status='needs_review',transcription_diplomatic=None,
                         issues=ref['issues']+[dict(code=override['code'],message=override['reason'],origin='pipeline_metadata_status_check')],
                         pipeline_metadata_override=override)
            r = {k:ref[k] for k in ['record_id','book_entry_id','headword_raw','dialect_id','dialect_name','pdf_page','printed_page','page_series','word_column','bbox_image','polygon_image','image_size','bbox_pdf','crop_path','page_image','layout_status','text_status','diacritic_status','tone_status','blank_status','issues']}
            for key in ['record_type','source_row_number','dialect_association_status','source_annotations','source_review_status','pipeline_metadata_override','ocr_evidence','context_crop_path','layout_geometry_status','source_polygon_clipped','polygon_image_unclipped']:
                if key in ref: r[key]=ref[key]
            if page_manifest.get('quality_flags') or page_manifest.get('quality_notes'):
                r['page_quality']={k:page_manifest[k] for k in ['quality_flags','quality_notes'] if k in page_manifest}
            if layout_history[ref['record_id']]: r['historical_layout_revisions']=layout_history[ref['record_id']]
            if 'labeling' in page_manifest: r['page_labeling']=page_manifest['labeling']
            windows_run=ref.get('ocr_evidence',{}).get('status')!='not_run'
            r.update(base_value=ref['agent_candidate'],base_provenance='agent_multimodal_ocr_reviewed_with_open_issues',
                     sources=[dict(method='agent多模态初读（原始候选）',raw=ref['ocr_raw_by_method']['agent_visual_initial'],provenance='agent_visual_initial'),
                              dict(method='本机Windows OCR（独立对照）' if windows_run else '本机Windows OCR（未运行）',raw=ref['ocr_raw_by_method'].get('Windows.Media.Ocr/en-US',''),provenance='local_ocr' if windows_run else 'not_run'),
                              dict(method='agent放大对图复核候选',raw=ref['agent_candidate'],reviewer=ref['reviewer'],date=ref['review_date'],provenance='agent_reviewed_candidate')],
                     historical_review={k:ref[k] for k in ['reviewer','review_date','review_scope','comparison_sheet','tone_sequence_checked']})
            r['historical_revisions']=page_history[ref['record_id']]
            r['base_fingerprint'] = fingerprint(r); records.append(r)
    assert len(records) == len({r['record_id'] for r in records})
    assert len(records) == len({(r['book_entry_id'],r['dialect_id'],r.get('source_row_number') if r['dialect_id'] is None else None) for r in records})
    for r in records:
        for pathkey in ['page_image','crop_path']: assert (ROOT/r[pathkey]).is_file(), (r['record_id'],pathkey)
        if r.get('context_crop_path'): assert (ROOT/r['context_crop_path']).is_file()
        w,h = r['image_size']; x0,y0,x1,y1 = r['bbox_image']
        assert 0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h
    out = ROOT/'data/proof'; out.mkdir(exist_ok=True,parents=True)
    manifest = dict(schema_version=1, manual_working_csv='data/excel_csv/词汇表.csv',manual_sha256=source_sha,
                    manual_snapshot=snapshot.relative_to(ROOT).as_posix(), manual_cells=manual_count,
                    ocr_cells=len(records)-manual_count,records=len(records),words=len({r['book_entry_id'] for r in records}),
                    pdf_pages=sorted({r['pdf_page'] for r in records}),
                    ocr_pdf_pages=imported_pages,source_statement_cells=sum(r.get('dialect_association_status')=='not_asserted_source_position_only' for r in records),
                    ordinary_words=len({r['book_entry_id'] for r in records if r['dialect_id'] is not None}),
                    coordinate_system='original page image pixels, top-left origin; bbox [left,top,right,bottom), polygon vertices; bbox_pdf in PDF points',
                    human_verified=0,manual_import_is_not_review=True,
                    revision_policy='shared confirmations and private drafts in collaboration SQLite; legacy JSONL is read-only; base fingerprint conflicts require review')
    from postprocess_ipa import attach, write_report
    attach(records)
    manifest['postprocessing'] = write_report(records)
    proof = ROOT/'proof'; proof.mkdir(exist_ok=True)
    payload = json.dumps(dict(manifest=manifest,records=records),ensure_ascii=False,separators=(',',':')).replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    assert working.read_bytes() == before, '人工工作CSV在导入中变化，请重跑以取得最新快照'
    from freeze_ocr_results import freeze
    freeze(ROOT)
    from build_ipa_palette import write_palette
    write_palette(ROOT)
    publish_proof_files([
        (out/'corpus.jsonl', lambda path: write_jsonl(path, records)),
        (out/'manifest.json', lambda path: path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')),
        (proof/'corpus.js', lambda path: path.write_text('window.PROOF_DATA = '+payload+';\n', encoding='utf-8')),
    ])
    print(json.dumps(manifest,ensure_ascii=False))


if __name__=='__main__': main()
