# -*- coding: utf-8 -*-
"""Assemble preserved multimodal readings, second visual review and local OCR evidence."""
import collections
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
    decisions = json.loads((DATA / 'ocr/C105_108_review_decisions.json').read_text(encoding='utf-8'))
    policies = decisions['policies']
    corrections = {(r['page'], r['row'], r['column']): r for r in decisions['corrections']}
    extras = collections.defaultdict(list)
    for r in decisions['specific_issues']:
        extras[(r['page'], r['row'], r['column'])].append({'code': r['code'], 'message': r['message']})
    with (DATA / 'ocr/C105_108_visual_readings.tsv').open(encoding='utf-8', newline='') as f:
        readings = list(csv.DictReader(f, delimiter='\t'))
    reading_map = {(int(r['pdf_page']), int(r['dialect_id'])): r for r in readings}
    assert len(readings) == len(reading_map) == 112, 'Missing/duplicate primary visual readings'
    local = {}
    for pp in (128,129,130,131):
        for rr in read_jsonl(DATA / f'ocr/pages/p{pp:04}/cells_initial.jsonl'):
            local[rr['record_id']]={'text':'','status':'not_run','reason':'本批仅独立多模态视觉识别；Windows OCR未运行，不虚构识别器一致性。'}
    assert len(local) == 392, 'Independent OCR did not cover all cells'
    rules = json.loads((DATA / 'phonology_rules.json').read_text(encoding='utf-8'))
    inv, _, reference_warnings = inventory(DATA / 'excel_csv/音系.csv', rules)
    dialects = {r['dialect_id']: r['name_vocabulary_excel'] for r in read_jsonl(DATA / 'dialects.jsonl')}
    allcells, revisions, warnings, page_summaries = [], [], [], []
    for page in range(128, 132):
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
                                layer='agent_candidate', source='C105_108 second multimodal inspection')
                page_revisions.append(revision)
            issues = list(extras[key]) if value else []
            marks = [c for c in value if unicodedata.combining(c)]
            legacy = sorted(set(value) & set(policies['legacy_glyphs']))
            if legacy:
                issues.append(dict(code='LEGACY_GLYPH_CHECK', message=policies['legacy_glyph_message'], glyphs=legacy))
            if marks:
                issues.append(dict(code='DIACRITIC_ENCODING_CHECK', message=policies['combining_message'], marks=marks))
            if '[?]' in value:
                issues.append(dict(code='UNRESOLVED_GLYPH', message='局部不可确定字形保留[?]，不凭语言点音系补写。'))
            parsed = parse_cell(value, r['dialect_id'], inv, rules)
            # Reference warnings do not prove a source reading wrong or invalidate a visually read tone.
            for w in parsed['warnings']:
                issues.append(dict(w, origin='phonology_reference_check'))
            visual_issues = [i for i in issues if i.get('origin') != 'phonology_reference_check'
                             and i['code'] not in ('SOURCE_THREE_DIGIT_TONE', 'LONG_READING_CHECK', 'SOURCE_UNUSUAL_TONE', 'MULTIPLE_READING')]
            text_status = 'needs_review' if visual_issues else 'verified'
            r.update(agent_candidate=value, transcription_diplomatic=value if not visual_issues else None,
                     ocr_raw_by_method={'agent_visual_initial': initial, 'Windows.Media.Ocr/en-US': local[r['record_id']]['text']},
                     ocr_evidence=local[r['record_id']], layout_status='verified', text_status=text_status,
                     tone_status=('needs_review' if any(i['code']=='SOURCE_MISSING_TONE' for i in issues) else 'verified') if value else 'not_applicable',
                     diacritic_status='needs_review' if marks or '[?]' in value or any(i['code']=='SOURCE_TIE_MARK_CHECK' for i in issues) else 'not_applicable',
                     blank_status='not_blank' if value else 'source_blank_agent_checked',
                     reviewer=decisions['reviewer'], review_date=decisions['review_date'],
                     review_scope=decisions['scope'], comparison_sheet=f'derived/ocr/p{page:04}/review-{((key[1]-1)//7)*7+1:02}.png',
                     tone_sequence_checked=TONES.findall(value), issues=issues, dialect_name=dialects[r['dialect_id']],
                     status='needs_review' if visual_issues or parsed['warnings'] else 'agent_checked')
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
    assert len(allcells) == len({r['record_id'] for r in allcells}) == 392
    assert len(revisions) == len(corrections)
    export = DATA / 'ocr/exports'
    export.mkdir(exist_ok=True, parents=True)
    words = {}
    for r in allcells:
        wide = words.setdefault(r['book_entry_id'], {'编号': r['book_entry_id'], '词汇': r['headword_raw']})
        wide[dialects[r['dialect_id']]] = r['agent_candidate']
    write_csv(export/'batch-C105_108.csv', words.values(), ['编号','词汇']+list(dialects.values()))
    write_csv(export/'batch-C105_108-status.csv', allcells, ['record_id','book_entry_id','headword_raw','dialect_id','pdf_page','agent_candidate','layout_status','text_status','diacritic_status','tone_status','blank_status','status','issues','crop_path'])
    write_jsonl(DATA/'ocr/C105_108_revisions.jsonl', revisions)
    write_jsonl(DATA/'ocr/C105_108_warnings.jsonl', warnings)
    write_jsonl(DATA/'ocr/C105_108_inventory_warnings.jsonl', reference_warnings)
    report = ROOT/'reports/ocr'; report.mkdir(exist_ok=True, parents=True)
    (report/'C105_108-warnings.log').write_text(''.join(f"WARNING {r['record_id']} {r['book_entry_id']} {r['code']} {r['message']} raw={r['raw']!r}\n" for r in warnings), encoding='utf-8')
    summary = dict(pages=page_summaries, cells=392, words=14, revisions=len(revisions),
                   source_blank=sum(r['source_blank'] for r in page_summaries),
                   unresolved_cells=sum(r['unresolved_cells'] for r in page_summaries),
                   warning_count=len(warnings), warning_codes=dict(collections.Counter(r['code'] for r in warnings)),
                   reference_warning_count=len(reference_warnings), human_verified=0,
                   visual_readings_sha256=hashlib.sha256((DATA/'ocr/C105_108_visual_readings.tsv').read_bytes()).hexdigest(),
                   decisions_sha256=hashlib.sha256((DATA/'ocr/C105_108_review_decisions.json').read_bytes()).hexdigest())
    (report/'C105_108-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
