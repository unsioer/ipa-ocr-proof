"""Read-only IPA parsing and reference-table screening. Python 3.9+, stdlib only."""
import argparse
import collections
import csv
import hashlib
import json
import logging
import re
import sys
import unicodedata as ud
from pathlib import Path

ROOT = Path(__file__).absolute().parents[1]
TONES = re.compile(r'[⁰¹²³⁴⁵⁶⁷⁸⁹0-9]+')
TRANSLATE_TONES = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
LEGACY_ASPIRATION = re.compile(r'(tʂ|tɕ|ts|dʑ|dʐ|dz|[ptkʈ])h')
DIALECT = re.compile(r'^\s*(\d+)[.．、]\s*')
BOOK_ID = re.compile(r'^\d{3,}-[1-9]\d*$')
OPEN = {'(': ')', '（': '）', '[': ']', '【': '】'}
CLOSE = set(OPEN.values())
SEPARATORS = set('或;；,，/、')
UNCERTAINTY = re.compile(r'/[?？]|\[[?？]\]|【[?？]】|[?？]')


def csv_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))


def column_name(index):
    result = ''
    while index:
        index, rem = divmod(index - 1, 26)
        result = chr(65 + rem) + result
    return result


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def warn(warnings, code, message, span=None, **details):
    item = dict(code=code, message=message)
    if span is not None:
        item['span'] = span
    if details:
        item['details'] = details
    if item not in warnings:
        warnings.append(item)


def inventory(path, rules):
    rows = csv_rows(path)
    header_index = next(i for i, r in enumerate(rows) if r and r[0].strip() == '语言点')
    headers = rows[header_index]
    boundary = headers.index(rules['onset_last_header'])
    inventories, entries, warnings = {}, [], []
    for ri, row in enumerate(rows[header_index + 1:], header_index + 2):
        if not row or not row[0].strip():
            continue
        match = DIALECT.match(row[0])
        if not match:
            raise ValueError(f'音系表A{ri}缺少语言点编号: {row[0]!r}')
        did = f'{int(match.group(1)):02}'
        if did in inventories:
            raise ValueError(f'音系表语言点编号重复: {did}')
        inv = dict(name=row[0], onsets=set(), rhymes=set())
        for ci in range(1, len(headers)):
            raw = row[ci] if ci < len(row) else ''
            kind = 'onsets' if ci <= boundary else 'rhymes'
            for token in raw.split():
                optional = token.startswith('(') and token.endswith(')')
                value = token[1:-1] if optional else token
                if not value:
                    continue
                # Parentheses in inventory indicate a listed optional symbol, not a new phoneme.
                inv[kind].add(value)
                entries.append(dict(dialect_id=did, kind=kind, symbol=value,
                                    inventory_cell=f'{column_name(ci+1)}{ri}',
                                    column_header=headers[ci], raw=raw, optional=optional,
                                    reference_status='unverified_reference_table'))
                if kind == 'onsets' and value not in headers[ci].split():
                    warnings.append(dict(code='REFERENCE_COLUMN_MISMATCH', dialect_id=did,
                                         inventory_cell=f'{column_name(ci+1)}{ri}', symbol=value,
                                         header=headers[ci], message='声母格内容与列标题不同，保留格内值，不自行修正。'))
        inventories[did] = inv
    return inventories, entries, warnings


def graphemes(text):
    """Keep every combining mark with its base; original codepoint order is untouched."""
    groups = []
    for ch in text:
        if ud.category(ch).startswith('M') and groups:
            groups[-1] += ch
        else:
            groups.append(ch)
    return groups


def pairs(body, onsets, rhymes):
    return [dict(onset=o, rhyme=body[len(o):]) for o in sorted(onsets | {''})
            if body.startswith(o) and body[len(o):] in rhymes]


def parse_syllable(body, tone_raw, span, inv, all_onsets, all_rhymes, rules, warnings, did):
    candidates = pairs(body, inv['onsets'], inv['rhymes'])
    reference_match = 'dialect_inventory'
    if not candidates:
        extensions = pairs(body, inv['onsets'], set(rules['syllabic_nuclei']))
        if extensions:
            candidates = extensions
            reference_match = 'syllabic_extension_unverified'
            warn(warnings, 'REFERENCE_EXTENSION', '成音节辅音结构可解析，但未列入该点韵母表；附标需对图核验。', span, body=body)
        else:
            other = pairs(body, all_onsets, all_rhymes)
            reference_match = 'outside_dialect_inventory' if other else 'unresolved'
            if other:
                candidates = other
                if not any(p['onset'] in inv['onsets'] | {''} for p in other):
                    warn(warnings, 'ONSET_NOT_IN_DIALECT', '声母未见于该点参考表；不是已确认错误。', span, candidates=other)
                if not any(p['rhyme'] in inv['rhymes'] for p in other):
                    warn(warnings, 'RHYME_NOT_IN_DIALECT', '韵母未见于该点参考表；不是已确认错误。', span, candidates=other)
                if not any(p['onset'] in inv['onsets'] | {''} and p['rhyme'] in inv['rhymes'] for p in other):
                    warn(warnings, 'NO_LOCAL_ANALYSIS', '跨点参考可分解，但该点没有完整的声韵组合分析。', span, body=body)
            else:
                warn(warnings, 'UNRESOLVED_SYLLABLE', '无法按现有声韵表完整分解；保留原串。', span, body=body)
            stripped = ''.join(ch for ch in body if not ud.category(ch).startswith('M'))
            near = []
            if stripped != body:
                for p in pairs(stripped, all_onsets, all_rhymes):
                    if p not in near:
                        near.append(p)
            if near:
                warn(warnings, 'DIACRITIC_REFERENCE_MISMATCH', '去附标后可匹配参考，仅作诊断；原附标未删除。', span, comparison_candidates=near)
    if len(candidates) > 1:
        warn(warnings, 'AMBIGUOUS_ANALYSIS', '存在多个完整声韵切分，不强行选择最长声母。', span, candidates=candidates)
    tone = tone_raw.translate(TRANSLATE_TONES)
    if any('0' <= c <= '9' for c in tone_raw):
        warn(warnings, 'ASCII_TONE_DIGITS', '调值含普通数字；原串不改，需核对上标与漏字。', span, tone_raw=tone_raw)
    if any(c not in rules['tone_digits'] for c in tone):
        warn(warnings, 'TONE_DIGIT_RANGE', '调值数字超出当前规则范围。', span, tone=tone)
    if len(tone) not in rules['tone_lengths']:
        warn(warnings, 'TONE_LENGTH', '调值位数不合当前两位/三位规则，可能漏录；不补数字。', span, tone=tone)
    tone_inventory = rules.get('tone_inventory_by_dialect', {}).get(did)
    if tone_inventory is not None and tone not in tone_inventory:
        warn(warnings, 'TONE_NOT_IN_REFERENCE', '调值未见于显式配置的该点调类；可能变调，需查原图。', span, tone=tone)
    return dict(body_raw=body, graphemes=graphemes(body), tone_raw=tone_raw,
                tone_digits=tone, span=span, candidates=candidates,
                selected=candidates[0] if len(candidates) == 1 else None,
                reference_match=reference_match,
                tone_inventory_checked=tone_inventory is not None)


def parse_cell(raw, did, inventories, rules):
    warnings, syllables, annotations = [], [], []
    if raw == '':
        return dict(raw=raw, status='empty_unknown', syllables=[], annotations=[], warnings=[])
    if did not in inventories:
        warn(warnings, 'MISSING_DIALECT_REFERENCE', '缺少该语言点的声韵参考表。')
    inv = inventories.get(did, dict(onsets=set(), rhymes=set()))
    all_onsets = set().union(*(v['onsets'] for v in inventories.values()))
    all_rhymes = set().union(*(v['rhymes'] for v in inventories.values()))
    for i, ch in enumerate(raw):
        if ud.category(ch) in ['Cf', 'Cc'] and ch not in '\r\n\t':
            warn(warnings, 'INVISIBLE_CHARACTER', '含零宽/控制字符。', [i, i+1], codepoint=f'U+{ord(ch):04X}')
        if ud.category(ch).startswith('M') and (i == 0 or raw[i-1].isspace() or raw[i-1] in SEPARATORS or TONES.fullmatch(raw[i-1])):
            warn(warnings, 'ORPHAN_DIACRITIC', '组合附标没有可确认的前接基字。', [i, i+1], codepoint=f'U+{ord(ch):04X}')
        if ch in "'’ʼʰ":
            warn(warnings, 'ASPIRATION_SPELLING', '送气采用U+2018（‘）；其他撇号/上标h仅提示，不自动替换。', [i, i+1], character=ch)
    for m in LEGACY_ASPIRATION.finditer(raw):
        warn(warnings, 'LEGACY_ASPIRATION_H', '声母簇后仍有旧式送气h写法。', list(m.span()), token=m.group())
    stack, buffer, start, branch, i = [], '', 0, 0, 0
    def flush(end):
        nonlocal buffer
        if buffer.strip():
            warn(warnings, 'MISSING_TONE', '片段未以调值结束；可能是漏调、注释或未识别字符。', [start, end], fragment=buffer)
        buffer = ''
    while i < len(raw):
        ch = raw[i]
        marker = UNCERTAINTY.match(raw, i)
        if marker:
            text = marker.group()
            span = list(marker.span())
            annotations.append(dict(text=text, span=span, group_depth=len(stack)))
            if text == '/?':
                warn(warnings, 'MANUAL_UNCERTAINTY', '此标记表示人工存疑；审核后仍可确认，标记原样保留。', span)
            else:
                warn(warnings, 'UNCERTAINTY_MARKER', '疑问标记原样保留。', span)
            i = marker.end()
            continue
        tm = TONES.match(raw, i)
        if tm:
            body = buffer.strip()
            body_start = start + len(buffer) - len(buffer.lstrip())
            if not body:
                warn(warnings, 'TONE_WITHOUT_SEGMENT', '调值前没有音段。', [i, tm.end()], tone=tm.group())
            else:
                item = parse_syllable(body, tm.group(), [body_start, tm.end()], inv, all_onsets, all_rhymes, rules, warnings, did)
                item.update(branch_index=branch, group_depth=len(stack))
                syllables.append(item)
            buffer = '';i = tm.end();start = i;continue
        if ch in OPEN:
            flush(i);stack.append((ch, i));start = i+1
        elif ch in CLOSE:
            flush(i)
            if not stack or OPEN[stack[-1][0]] != ch:
                warn(warnings, 'UNBALANCED_BRACKET', '括号不配对。', [i, i+1])
            else:
                stack.pop()
            start = i+1
        elif ch in SEPARATORS:
            flush(i);branch += 1;start = i+1
        elif '\u4e00' <= ch <= '\u9fff':
            flush(i)
            j=i+1
            while j < len(raw) and '\u4e00' <= raw[j] <= '\u9fff' and raw[j] != '或':j+=1
            annotations.append(dict(text=raw[i:j], span=[i,j], group_depth=len(stack)))
            i=j;start=i;continue
        elif ch == '*':
            flush(i);annotations.append(dict(text='*',span=[i,i+1],group_depth=len(stack)));start=i+1
        elif ch.isspace() and not buffer:
            start=i+1
        else:
            if not buffer:start=i
            buffer += ch
        i += 1
    flush(len(raw))
    for _, pos in stack:
        warn(warnings, 'UNBALANCED_BRACKET', '左括号没有配对的右括号。', [pos, pos+1])
    if not syllables and UNCERTAINTY.sub('', raw).strip():
        warn(warnings, 'NO_SYLLABLE', '非空格未解析到带调音节。')
    return dict(raw=raw, status='warning' if warnings else 'parsed_reference_only',
                syllables=syllables, annotations=annotations, warnings=warnings)


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--vocabulary', type=Path, default=ROOT/'data/excel_csv/词汇表.csv')
    ap.add_argument('--inventory', type=Path, default=ROOT/'data/excel_csv/音系.csv')
    ap.add_argument('--rules', type=Path, default=ROOT/'data/phonology_rules.json')
    ap.add_argument('--output-dir', type=Path, default=ROOT/'reports/phonology')
    ap.add_argument('--fail-on-warning', action='store_true', help='检查流水线使用：存在warning时返回1；默认仍返回0')
    args=ap.parse_args(argv)
    inputs=[args.vocabulary,args.inventory,args.rules]
    args.output_dir.mkdir(parents=True,exist_ok=True)
    output_names=['warnings.log','parsed.jsonl','warnings.jsonl','warnings.csv','inventory.jsonl','inventory_warnings.jsonl','summary.json']
    if any(p.absolute() == (args.output_dir/n).absolute() for p in inputs for n in output_names):
        print('输出路径与输入文件重合，拒绝覆盖。',file=sys.stderr);return 2
    logger=logging.getLogger('phonology');logger.setLevel(logging.WARNING);logger.handlers.clear();logger.propagate=False
    handler=logging.FileHandler(args.output_dir/'warnings.log',mode='w',encoding='utf-8');handler.setFormatter(logging.Formatter('%(levelname)s %(message)s'));logger.addHandler(handler)
    before={}
    try:
        before={str(p):sha(p) for p in inputs}
        (args.output_dir/'summary.json').write_text(json.dumps(dict(run_status='running',input_sha256=before),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        rules=json.loads(args.rules.read_text(encoding='utf-8-sig'))
        inv, entries, reference_warnings=inventory(args.inventory,rules)
        rows=csv_rows(args.vocabulary)
        header_index=next(i for i,r in enumerate(rows) if r[:2]==['编号','词汇'])
        headers=rows[header_index];dialects={}
        for ci,h in enumerate(headers[2:],2):
            m=DIALECT.match(h)
            if not m:raise ValueError(f'词汇表列{column_name(ci+1)}缺少语言点编号')
            did=f'{int(m.group(1)):02}'
            if did in dialects.values():raise ValueError(f'词汇表语言点列编号重复: {did}')
            dialects[ci]=did
        provenance={}
        path=ROOT/'data/cells.jsonl'
        if path.exists():
            for line in path.read_text(encoding='utf-8').splitlines():
                r=json.loads(line);provenance[(r.get('book_entry_id'),r['dialect_id'])]=r
        results=[];warning_rows=[];seen=set()
        for ri,row in enumerate(rows[header_index+1:],header_index+2):
            if not any(row):continue
            if len(row)!=len(headers):raise ValueError(f'词汇表第{ri}行列数{len(row)}与表头{len(headers)}不同')
            entry,word=row[:2];row_warnings=[]
            if not BOOK_ID.fullmatch(entry):warn(row_warnings,'BOOK_ID_FORMAT','编号应如002-1。')
            if entry in seen:warn(row_warnings,'DUPLICATE_BOOK_ID','词目编号重复。')
            seen.add(entry)
            for ci,did in dialects.items():
                result=parse_cell(row[ci],did,inv,rules)
                for w in row_warnings:result['warnings'].append(w.copy());result['status']='warning'
                ref=provenance.get((entry,did),{})
                result.update(book_entry_id=entry,headword=word,dialect_id=did,dialect=headers[ci],csv_cell=f'{column_name(ci+1)}{ri}',record_id=ref.get('record_id'),pdf_page=ref.get('pdf_page'),crop_path=ref.get('crop_path'))
                for w in result['warnings']:
                    wr=dict(book_entry_id=entry,headword=word,dialect_id=did,csv_cell=result['csv_cell'],record_id=result['record_id'],pdf_page=result['pdf_page'],crop_path=result['crop_path'],raw=result['raw'],**w)
                    warning_rows.append(wr)
                    logger.warning('%s %s %s %s %s %s raw=%r',w['code'],entry,word,did,result['csv_cell'],w['message'],row[ci])
                results.append(result)
        for w in reference_warnings:logger.warning('%s %s',w['code'],json.dumps(w,ensure_ascii=False))
        for name,records in [('parsed.jsonl',results),('warnings.jsonl',warning_rows),('inventory_warnings.jsonl',reference_warnings),('inventory.jsonl',entries)]:
            (args.output_dir/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),encoding='utf-8')
        fields=['book_entry_id','headword','dialect_id','csv_cell','record_id','pdf_page','code','message','span','details','raw','crop_path']
        with (args.output_dir/'warnings.csv').open('w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
            for r in warning_rows:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()})
        summary=dict(run_status='complete',input_sha256=before,input_unchanged=all(sha(p)==before[str(p)] for p in inputs),cells=len(results),nonempty=sum(bool(r['raw']) for r in results),syllables=sum(len(r['syllables']) for r in results),statuses=dict(collections.Counter(r['status'] for r in results)),warning_count=len(warning_rows),warning_codes=dict(collections.Counter(r['code'] for r in warning_rows)),reference_warning_count=len(reference_warnings),tone_inventory_configured=sorted(rules.get('tone_inventory_by_dialect',{})),interpretation='warning=需复核；parsed_reference_only不是IPA已审定，empty_unknown不是无此词。',span_unit='Python Unicode codepoint offsets, zero-based, end-exclusive')
        (args.output_dir/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        assert summary['input_unchanged'],'Input modified during read-only run'
        print(json.dumps(summary,ensure_ascii=False))
        return int(args.fail_on_warning and bool(warning_rows or reference_warnings))
    except (ValueError,StopIteration,KeyError,OSError,csv.Error) as exc:
        logger.warning('INPUT_OR_RULE_ERROR %s',exc)
        (args.output_dir/'summary.json').write_text(json.dumps(dict(run_status='failed',error=str(exc),input_sha256=before,warning='本次失败，不能将目录中旧的解析文件当作本次结果。'),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(f'输入/规则错误：{exc}',file=sys.stderr);return 2
    finally:
        handler.close();logger.removeHandler(handler)


if __name__=='__main__':sys.exit(main())
