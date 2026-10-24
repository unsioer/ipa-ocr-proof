# -*- coding: utf-8 -*-
"""Assemble preserved multimodal readings, second visual review and local OCR evidence."""
import collections
import argparse
import csv
import hashlib
import json
import unicodedata
from pathlib import Path
from parse_phonology import inventory, parse_cell, TONES

ROOT = Path(__file__).absolute().parents[1]
DATA = ROOT / 'data'


def read_jsonl(path):
    return [json.loads(s) for s in path.read_text(encoding='utf-8').splitlines() if s.strip()]


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v for k, v in row.items()})


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--batch",required=True);ap.add_argument("--metadata",type=Path,required=True);args=ap.parse_args()
    batch=args.batch;metas=json.loads(args.metadata.read_text(encoding="utf-8"));pages=[m["pdf_page"] for m in metas];expected_cells=sum(len(m["words"])*28 for m in metas);expected_words=sum(len(m["words"]) for m in metas)
    decisions = json.loads((DATA / f'ocr/{batch}_review_decisions.json').read_text(encoding='utf-8'))
    policies = decisions['policies']
    corrections = {(r['page'], r['row'], r['column']): r for r in decisions['corrections']}
    extras = collections.defaultdict(list)
    for r in decisions['specific_issues']:
        extras[(r['page'], r['row'], r['column'])].append({'code': r['code'], 'message': r['message']})
    with (DATA / f'ocr/{batch}_visual_readings.tsv').open(encoding='utf-8', newline='') as f:
        readings = list(csv.DictReader(f, delimiter='\t'))
    reading_map = {(int(r['pdf_page']), int(r['dialect_id'])): r for r in readings}
    assert len(readings) == len(reading_map) == len(pages)*28, 'Missing/duplicate primary visual readings'
    local_path=DATA / f'ocr/{batch}_windows_ocr.jsonl'
    local = {Path(r['image']).stem: r for r in read_jsonl(local_path)} if local_path.exists() else {}
    assert not local or len(local) == expected_cells, 'Independent OCR did not cover all cells'
    rules = json.loads((DATA / 'phonology_rules.json').read_text(encoding='utf-8'))
    inv, _, reference_warnings = inventory(DATA / 'excel_csv/音系.csv', rules)
    dialects = {r['dialect_id']: r['name_vocabulary_excel'] for r in read_jsonl(DATA / 'dialects.jsonl')}
    allcells, revisions, warnings, page_summaries = [], [], [], []
    for page in pages:
        folder = DATA / f'ocr/pages/p{page:04}'
        cells = read_jsonl(folder / 'cells_initial.jsonl')
        reviews, page_revisions, page_warnings = [], [], []
        for r in cells:
            key = page, int(r['dialect_id']), r['word_column']
            initial = reading_map[key[:2]][f'c{key[2]}']
            change = corrections.get(key)
            value = change['new'] if change else initial
            if change:
                assert value != initial
                revision = dict(record_id=r['record_id'], old_value=initial, new_value=value,
                                reason=change['reason'], reviewer=decisions['reviewer'],
                                review_date=decisions['review_date'], crop_path=r['crop_path'],
                                layer='agent_candidate', source=f'{batch} second multimodal inspection')
                page_revisions.append(revision)
            issues = list(extras[key])
            marks = [c for c in unicodedata.normalize('NFD',value.replace('ç','')) if unicodedata.combining(c)]
            legacy = sorted(set(value) & set(policies['legacy_glyphs']))
            if legacy:
                issues.append(dict(code='LEGACY_GLYPH_CHECK', message=policies['legacy_glyph_message'], glyphs=legacy))
            if marks:
                issues.append(dict(code='DIACRITIC_ENCODING_CHECK', message=policies['combining_message'], marks=marks))
            if '[?]' in value:
                issues.append(dict(code='UNRESOLVED_GLYPH', message='局部不可确定字形保留[?]，不凭语言点音系补写。'))
            han_only=bool(value) and all('\u4e00'<=ch<='\u9fff' or ch.isspace() for ch in value)
            if han_only:issues.append(dict(code='SOURCE_HAN_TEXT',message='Original source is a Chinese-only annotation; retained, not blank or IPA.'))
            parsed = dict(warnings=[]) if han_only else parse_cell(value, r['dialect_id'], inv, rules)
            # Reference warnings do not prove a source reading wrong or invalidate a visually read tone.
            for w in parsed['warnings']:
                issues.append(dict(w, origin='phonology_reference_check'))
            visual_issues = [i for i in issues if i.get('origin') != 'phonology_reference_check'
                             and i['code'] not in ('SOURCE_THREE_DIGIT_TONE', 'LONG_READING_CHECK')]
            text_status = 'needs_review' if visual_issues else 'verified'
            r.update(agent_candidate=value, transcription_diplomatic=value if not visual_issues else None,
                     ocr_raw_by_method={'agent_visual_initial': initial, 'Windows.Media.Ocr/en-US': local.get(r['record_id'],{}).get('text','')},
                     ocr_evidence=local.get(r['record_id'],dict(status='not_run',reason='Independent Windows OCR omitted for this batch; empty method value is not source blank evidence.')), layout_status='verified', text_status=text_status,
                     tone_status='not_applicable' if han_only else ('needs_review' if key in {tuple(v) for v in decisions.get('tone_needs_review',[])} else 'verified') if value else 'not_applicable',
                     diacritic_status='not_applicable' if han_only else 'needs_review' if marks or '[?]' in value or decisions.get('source_annotations',{}).get(r['record_id']) else 'not_applicable',
                     blank_status='not_blank' if value else 'source_blank_agent_checked',
                     reviewer=decisions['reviewer'], review_date=decisions['review_date'],
                     review_scope=decisions['scope'], comparison_sheet=f'derived/ocr/p{page:04}/review-{((key[1]-1)//7)*7+1:02}.png',
                     tone_sequence_checked=TONES.findall(value), issues=issues, dialect_name=dialects[r['dialect_id']],
                     status='needs_review' if visual_issues or parsed['warnings'] else 'agent_checked')
            r['source_annotations'] = decisions.get('source_annotations',{}).get(r['record_id'],[])
            if r['source_annotations']: r['diacritic_status']='needs_review'
            reviews.append({k: r[k] for k in ['record_id', 'layout_status', 'text_status', 'tone_status', 'diacritic_status', 'blank_status', 'reviewer', 'review_date', 'review_scope', 'comparison_sheet', 'tone_sequence_checked', 'issues']})
            for issue in issues:
                page_warnings.append(dict(record_id=r['record_id'], book_entry_id=r['book_entry_id'],
                                          pdf_page=page, dialect_id=r['dialect_id'], raw=value,
                                          crop_path=r['crop_path'], **issue))
        write_jsonl(folder / 'cells.jsonl', cells)
        write_jsonl(folder / 'reviews.jsonl', reviews)
        write_jsonl(folder / 'revisions.jsonl', page_revisions)
        write_jsonl(folder / 'warnings.jsonl', page_warnings)
        manifest = json.loads((folder / 'manifest.json').read_text(encoding='utf-8'))
        summary = dict(pdf_page=page, printed_page=page-23, words=len(manifest['words']), cells=len(cells),
                       source_blank=sum(not r['agent_candidate'] for r in cells),
                       agent_visual_checked=len(cells), layout_verified=len(cells),
                       tone_verified=sum(r['tone_status']=='verified' for r in cells),
                       diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in cells),
                       unresolved_cells=sum(r['status']=='needs_review' for r in cells), human_verified=0)
        manifest.update(stage='agent_reviewed_with_open_issues', layout_review=dict(reviewer=decisions['reviewer'],
                        date=decisions['review_date'], result='28 data rows and actual word columns checked; no clipped current-cell text observed',
                        evidence=f'derived/ocr/p{page:04}/overlay.png'), summary=summary)
        (folder / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
        allcells.extend(cells); revisions.extend(page_revisions); warnings.extend(page_warnings); page_summaries.append(summary)
    assert len(allcells) == len({r['record_id'] for r in allcells}) == expected_cells
    assert len(revisions) == len(corrections)
    export = DATA / 'ocr/exports'
    export.mkdir(exist_ok=True, parents=True)
    words = {}
    for r in allcells:
        wide = words.setdefault(r['book_entry_id'], {'编号': r['book_entry_id'], '词汇': r['headword_raw']})
        wide[dialects[r['dialect_id']]] = r['agent_candidate']
    write_csv(export/f'batch-{batch}.csv', words.values(), ['编号','词汇']+list(dialects.values()))
    write_csv(export/f'batch-{batch}-status.csv', allcells, ['record_id','book_entry_id','headword_raw','dialect_id','pdf_page','agent_candidate','layout_status','text_status','diacritic_status','tone_status','blank_status','status','issues','crop_path'])
    write_jsonl(DATA/f'ocr/{batch}_revisions.jsonl', revisions)
    write_jsonl(DATA/f'ocr/{batch}_warnings.jsonl', warnings)
    write_jsonl(DATA/f'ocr/{batch}_inventory_warnings.jsonl', reference_warnings)
    report = ROOT/'reports/ocr'; report.mkdir(exist_ok=True, parents=True)
    (report/f'{batch}-warnings.log').write_text(''.join(f"WARNING {r['record_id']} {r['book_entry_id']} {r['code']} {r['message']} raw={r['raw']!r}\n" for r in warnings), encoding='utf-8')
    summary = dict(pages=page_summaries, cells=expected_cells, words=expected_words, revisions=len(revisions),
                   source_blank=sum(r['source_blank'] for r in page_summaries),
                   unresolved_cells=sum(r['unresolved_cells'] for r in page_summaries),
                   warning_count=len(warnings), warning_codes=dict(collections.Counter(r['code'] for r in warnings)),
                   reference_warning_count=len(reference_warnings), human_verified=0,
                   visual_readings_sha256=hashlib.sha256((DATA/f'ocr/{batch}_visual_readings.tsv').read_bytes()).hexdigest(),
                   decisions_sha256=hashlib.sha256((DATA/f'ocr/{batch}_review_decisions.json').read_bytes()).hexdigest())
    (report/f'{batch}-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
