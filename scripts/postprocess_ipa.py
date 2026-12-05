"""Derived IPA postprocessing. Never overwrite source OCR or human reviews."""
import collections
import hashlib
import json
import re
import unicodedata as ud
from functools import lru_cache
from pathlib import Path

from parse_phonology import csv_rows, inventory, parse_cell

ROOT = Path(__file__).absolute().parents[1]
RULE = 'rhyme_gamma_to_rams_horn_v1'
G_RULE = 'ascii_g_to_ipa_g_v1'
PIPELINE = 'ipa_postprocessing_v20'
GREEK_GAMMA_RULE = 'greek_gamma_to_ipa_gamma_v1'
DENTAL_N_RULE = 'dental_n_to_curled_n_v1'
RHYME_L_RULE = 'rhyme_retroflex_lateral_to_apical_vowel_v1'
FINAL_B_RULE = 'pre_tone_b_to_open_back_rounded_v1'
ASCII_TONE_RULE = 'ascii_tone_digits_to_superscript_v1'
LOW_LINE_RULE = 'macron_below_to_combining_minus_v1'
RHOTIC_SCHWA_RULE = 'rhotic_schwa_to_r_colored_schwa_v1'
RHOTIC_SCHWA = re.compile(r'ə[\u0320\u0331]˞|ə˞[\u0320\u0331]?|ɚ\u0331')
SYLLABIC_M_RULE = 'syllabic_m_dot_to_vertical_line_v1'
SYLLABIC_M = re.compile(r'(?:m[\u0300-\u036f]*\u0323|ṃ)[\u0300-\u036f]*(?=[⁰¹²³⁴⁵⁶⁷⁸⁹0-9])')
PLAIN_U_RULE = 'u_back_unrounded_to_back_unrounded_v1'
SUPERSCRIPT_U_RULE = 'u_superscript_u_to_back_unrounded_v1'
IOTA_RULE = 'latin_iota_to_retroflex_hook_v1'
S_RETRACTED_RULE = 'retracted_s_to_retroflex_s_v1'
U_RHYME_RULE = 'retracted_u_back_unrounded_to_back_unrounded_v1'
U_RHYME_SOURCE = 'u̠ɯ̠'
U_RHYME_TARGET = 'ɯ̠'
CHAR_RULES = {'ε':('ɛ','greek_epsilon_to_latin_open_e_v1'), 'g':('ɡ',G_RULE), 'ç':('ɕ','c_cedilla_to_ipa_curl_c_v1'),
              'A':('ᴀ','ascii_A_to_small_capital_A_v1'), 'E':('ᴇ','ascii_E_to_small_capital_E_v1'),
              '\u0331':('\u0320',LOW_LINE_RULE), 'ω':('ɷ','greek_omega_to_closed_omega_v1')}
EXPANSION_RULES = {'\u02a3':('dz','dz_digraph_to_letter_pair_v1'),
                   '\u02a4':('dʒ','dezh_digraph_to_letter_pair_v1'),
                   '\u02a5':('dʑ','dzcurl_digraph_to_letter_pair_v1'),
                   '\u02a6':('ts','ts_digraph_to_letter_pair_v1'),
                   '\u02a7':('tʃ','tesh_digraph_to_letter_pair_v1'),
                   '\u02a8':('tɕ','tcurl_digraph_to_letter_pair_v1')}
RULE_IDS = [RULE, *(rule for _,rule in CHAR_RULES.values()), U_RHYME_RULE, S_RETRACTED_RULE, IOTA_RULE, PLAIN_U_RULE, ASCII_TONE_RULE, FINAL_B_RULE, SUPERSCRIPT_U_RULE,
            *(rule for _,rule in EXPANSION_RULES.values()), RHYME_L_RULE, DENTAL_N_RULE, GREEK_GAMMA_RULE,
            RHOTIC_SCHWA_RULE, SYLLABIC_M_RULE]
VOWELS = set('aeiouyæɑɒɔəɛεɤɪɯɷɸɿʅʉʌʏᴀᴇœʊᴅω')
CONSONANTS = set('bcdfghjklmnpqrstvwxzŋȵɕɖɟɡɣɦɬɲɳʂʈʐʑʔχçʝʃʒɭɽɾɹɻɱɴɢʁʋʎθðẓ')


def without_marks(text):
    return ''.join(c for c in text if not ud.category(c).startswith('M'))


def rhotic_schwa_replacement(text):
    return 'ɚ' if text == 'ə˞' else 'ɚ\u0320'


def syllabic_m_replacement(text):
    return text.replace('ṃ', 'm\u0329').replace('\u0323', '\u0329')


def normalize_current_reading(text):
    text = text.replace('\u200b', '').replace('\u00a0', ' ')
    text = text.replace('\u03b5', '\u025b')
    text = text.replace('\u0331', '\u0320')
    text = RHOTIC_SCHWA.sub(lambda match: rhotic_schwa_replacement(match.group()), text)
    text = SYLLABIC_M.sub(lambda match: syllabic_m_replacement(match.group()), text)
    return ud.normalize('NFD', text)


@lru_cache(maxsize=1)
def context():
    rules = json.loads((ROOT/'data/phonology_rules.json').read_text(encoding='utf-8'))
    inventories, _, _ = inventory(ROOT/'data/excel_csv/音系.csv', rules)
    onsets = set().union(*(i['onsets'] for i in inventories.values()))
    # ASCII g is an existing OCR spelling; this alias only locates the onset.
    onsets |= {o.replace('ɡ', 'g') for o in onsets}
    onsets = {without_marks(o) for o in onsets} | {''}
    rhymes = {without_marks(r) for i in inventories.values() for r in i['rhymes']}
    return rules, inventories, onsets, rhymes


@lru_cache(maxsize=None)
def reference_has_rhyme_text(symbol):
    rules,inventories,_,_=context()
    if any(symbol in r for inv in inventories.values() for r in inv['rhymes']):return True
    rows=csv_rows(ROOT/'data/excel_csv/音系.csv')
    header=next(row for row in rows if row and row[0]=='语言点')
    return any(symbol in h for h in header[header.index(rules['onset_last_header'])+1:])


def gamma_postprocess(raw, dialect_id=None):
    if 'ɣ' not in raw:
        return dict(value=raw, changes=[], warnings=[])
    rules, inventories, onsets, rhymes = context()
    parsed = parse_cell(raw, dialect_id, inventories, rules)
    changes, warnings, covered = [], [], set()
    for syllable in parsed['syllables']:
        body = syllable['body_raw']; start = syllable['span'][0]
        positions = [i for i,c in enumerate(body) if c=='ɣ']
        if not positions: continue
        end = syllable['span'][1]
        if raw[start:start+len(body)] != body or (start and raw[start-1] in '?？'):
            covered.update(i for i in range(start, end) if raw[i] == 'ɣ')
            warnings.append(dict(code='GAMMA_POSITION_UNRESOLVED', span=syllable['span'],
                                 fragment=raw[start:end],
                                 message='疑问标记邻接ɣ所在音节，保留原串待核。'))
            continue
        covered.update(start+i for i in positions)
        plain = without_marks(body)
        analyses = []
        for onset in onsets:
            if not plain.startswith(onset): continue
            rhyme = plain[len(onset):]
            if rhyme and rhyme.replace('ɣ','ɤ') in rhymes:
                # Locate the boundary in original codepoints; retain all marks.
                base_index = 0; replace = []
                for i,c in enumerate(body):
                    if ud.category(c).startswith('M'): continue
                    if c=='ɣ' and base_index>=len(onset): replace.append(start+i)
                    base_index += 1
                analyses.append(tuple(replace))
        choices = set(analyses)
        basis='all_reference_splits_agree_on_rhyme_position'
        if not choices:
            bases=[(i,c) for i,c in enumerate(body) if not ud.category(c).startswith('M')]
            letters=''.join(c for _,c in bases)
            # The reference is not a whitelist. Recognize clear C+ɣ(V) shapes
            # even for unlisted consonants/rhymes; never rewrite source marks.
            first=letters.find('ɣ')
            prefix=letters[:first].replace('‘','')
            if first==0 and len(letters)>1 and letters[1] in VOWELS:
                choices={()}  # ɣV is an onset, regardless of reference coverage.
            elif first>0 and prefix and all(c in CONSONANTS for c in prefix) and all(c in VOWELS or c in 'ŋnr˞ᵘ' for c in letters[first+1:]):
                choices={(start+bases[first][0],)}
            basis='clear_segment_position_outside_reference_inventory'
        if len(choices)==1:
            for index in next(iter(choices)):
                changes.append(dict(rule_id=RULE, span=[index,index+1], old='ɣ', new='ɤ',
                                    syllable=body+syllable['tone_raw'], basis=basis))
        else:
            warnings.append(dict(code='GAMMA_POSITION_AMBIGUOUS' if choices else 'GAMMA_POSITION_UNRESOLVED',
                                 span=syllable['span'], fragment=body+syllable['tone_raw'],
                                 message='ɣ位置无法由现有参考明确切分，保留原串待核。'))
    for i,c in enumerate(raw):
        if c=='ɣ' and i not in covered:
            warnings.append(dict(code='GAMMA_WITHOUT_TONED_SYLLABLE',span=[i,i+1],fragment=raw,
                                 message='未解析为完整带调音节，保留ɣ待核。'))
    value = list(raw)
    for change in changes: value[change['span'][0]]='ɤ'
    return dict(value=''.join(value), changes=changes, warnings=warnings)


def postprocess(raw, dialect_id=None):
    # Letter mappings are one codepoint to one codepoint, so source spans stay valid.
    # Apply letters before positional analysis to make the combined rules idempotent.
    value=list(raw); changes=[]
    char_rules=CHAR_RULES
    if 'ɩ' in raw and not reference_has_rhyme_text('ɩ'):
        char_rules={**CHAR_RULES,'ɩ':('ʅ',IOTA_RULE)}
    for index, char in enumerate(raw):
        if char in char_rules:
            new,rule=char_rules[char];value[index]=new
            changes.append(dict(rule_id=rule,span=[index,index+1],old=char,new=new,
                                basis='user_authorized_mapping_when_character_absent_from_rhyme_reference' if rule==IOTA_RULE else 'user_authorized_exact_character_mapping'))
    # Both rules require a phonetic body followed by a tone, rather than a
    # standalone number or an annotation containing a number.
    if 'ɭ' in raw or 'b' in raw or re.search('[0-9]', raw):
        rules,inventories,_,_=context()
        parsed=parse_cell(''.join(value),dialect_id,inventories,rules)
        superscripts=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
        for syllable in parsed['syllables']:
            body=syllable['body_raw']
            end=syllable['span'][1]; start=end-len(syllable['tone_raw'])
            phonetic=all(c in VOWELS|CONSONANTS or 0x0250<=ord(c)<=0x02af or 0x1d00<=ord(c)<=0x1dbf or ud.category(c).startswith('M') or c in "‘’'ʼʰ˞ᵘːˑβθδφ" for c in body)
            if not phonetic or (end<len(raw) and raw[end] in '.．') or (start and raw[start-1] in '.．'):
                continue
            if 'ɭ' in body and syllable['span'][0] + len(body) == start:
                index = body.rindex('ɭ')
                prefix = without_marks(body[:index]).rstrip("‘’'ʼʰ")
                marks = body[index+1:]
                # A lateral before a vowel or after a vowel is not the nucleus.
                # For an onsetless syllable, require the point's attested ʅ rhyme.
                onset_ok = (all(c in CONSONANTS for c in prefix) if prefix else
                            'ʅ' in inventories.get(dialect_id, {}).get('rhymes', set()))
                if onset_ok and all(ud.category(c).startswith('M') for c in marks) and '̩' not in marks:
                    pos = syllable['span'][0] + index
                    value[pos] = 'ʅ'
                    changes.append(dict(rule_id=RHYME_L_RULE, span=[pos,pos+1], old='ɭ', new='ʅ',
                                        basis='sole_nucleus_of_toned_syllable'))
            # A final combining mark belongs to the vowel and stays attached.
            # The body must actually touch the tone, even if the parser trimmed it.
            if 'b' in body and syllable['span'][0] + len(body) == start:
                final = without_marks(body)[-1:]
                if final == 'b':
                    index = syllable['span'][0] + body.rindex('b')
                    value[index] = 'ɒ'
                    changes.append(dict(rule_id=FINAL_B_RULE, span=[index,index+1], old='b', new='ɒ',
                                        basis='user_authorized_final_base_before_tone_digits'))
            for index in range(start,end):
                if raw[index] in '0123456789':
                    new=raw[index].translate(superscripts);value[index]=new
                    changes.append(dict(rule_id=ASCII_TONE_RULE,span=[index,index+1],old=raw[index],new=new,basis='ASCII_digit_in_phonetic_syllable_tone_position; digit_value_unchanged'))
    result = gamma_postprocess(''.join(value), dialect_id)
    result['changes'].extend(changes)
    # Apply the literal Greek mapping after the positional rule for source IPA ɣ.
    if 'γ' in raw:
        result['value'] = result['value'].replace('γ', 'ɣ')
        for index, char in enumerate(raw):
            if char == 'γ':
                result['changes'].append(dict(rule_id=GREEK_GAMMA_RULE, span=[index,index+1],
                                              old='γ', new='ɣ', basis='user_authorized_exact_character_mapping'))
    collapse_u=False
    if 'u̠' in result['value'] and 'ɯ̠' in result['value']:
        _, inventories, _, _ = context()
        collapse_u=not any(U_RHYME_SOURCE in inv['rhymes'] for inv in inventories.values())
    # Locate all shortening rules before applying any of them, keeping original spans.
    sequence_pattern = r's̠|(?:u̠|u)+ɯ̠|u+ɯ' if collapse_u else r's̠|u+ɯ'
    if 'uᵘ' in raw and not reference_has_rhyme_text('uᵘ'):
        sequence_pattern += '|uᵘ'
    pattern = re.compile(sequence_pattern + '|n̪|' + RHOTIC_SCHWA.pattern + '|' + SYLLABIC_M.pattern)
    def sequence_mapping(match):
        text=match.group()
        if text.startswith(('m', 'ṃ')):
            return SYLLABIC_M_RULE, syllabic_m_replacement(text)
        if RHOTIC_SCHWA.fullmatch(text):
            return RHOTIC_SCHWA_RULE, rhotic_schwa_replacement(text)
        if text == 'n̪':
            return DENTAL_N_RULE, 'ȵ'
        if text == 'uᵘ':
            return SUPERSCRIPT_U_RULE, 'ɯ'
        if text=='s̠':return S_RETRACTED_RULE,'ʂ'
        prefix=text[:text.index('ɯ')]
        rule=PLAIN_U_RULE if prefix.count('u')>prefix.count('u̠') else U_RHYME_RULE
        return rule,'ɯ̠' if text.endswith('ɯ̠') else 'ɯ'
    # Rebuild the shortened value once while tracking each output codepoint's
    # origin index in raw. Every earlier phase maps one codepoint to one
    # codepoint, so value indices still align with raw here; only the
    # shortening replacements below shift them.
    segments=[]; origin=[]; cursor=0
    for match in pattern.finditer(result['value']):
        rule,new=sequence_mapping(match)
        result['changes']=[c for c in result['changes'] if not (c['rule_id']==LOW_LINE_RULE and match.start()<=c['span'][0]<match.end())]
        change=dict(rule_id=rule,span=list(match.span()),old=raw[match.start():match.end()],new=new,
                    basis='user_authorized_mapping_when_exact_rhyme_absent_from_reference' if rule in (U_RHYME_RULE, SUPERSCRIPT_U_RULE) else 'user_authorized_exact_sequence_mapping')
        if rule==PLAIN_U_RULE and 'u̠' in match.group():change['also_applies_rule']=U_RHYME_RULE
        result['changes'].append(change)
        segments.append(result['value'][cursor:match.start()]); origin.extend(range(cursor,match.start()))
        segments.append(new); origin.extend([match.start()]*len(new))
        cursor=match.end()
    segments.append(result['value'][cursor:]); origin.extend(range(cursor,len(result['value'])))
    result['value']=''.join(segments)
    # One-to-many expansions go last. Their target characters never occur in
    # any earlier rule's span or replacement output, so spans keep referring to
    # original codepoints and reverse replay stays exact.
    if any(ch in EXPANSION_RULES for ch in result['value']):
        expanded=[]
        for index,ch in enumerate(result['value']):
            if ch in EXPANSION_RULES:
                new,rule=EXPANSION_RULES[ch]; start=origin[index]
                result['changes'].append(dict(rule_id=rule,span=[start,start+1],old=raw[start:start+1],new=new,
                                    basis='user_authorized_exact_character_mapping'))
                expanded.append(new)
            else: expanded.append(ch)
        result['value']=''.join(expanded)
    # All spans refer to original Unicode codepoints, including after shortening rules.
    result['changes'].sort(key=lambda c:c['span'][0])
    return result


def attach(records):
    for record in records:
        result = postprocess(record['base_value'], record.get('dialect_id'))
        record['postprocessed_value'] = result['value']
        record.pop('postprocessing',None)
        if result['changes'] or result['warnings']:
            record['postprocessing'] = dict(rule_id=PIPELINE, rule_ids=RULE_IDS, **result)
    return records


def write_report(records, root=ROOT):
    folder = root/'data/postprocessing'/PIPELINE; folder.mkdir(parents=True,exist_ok=True)
    changes, warnings = [], []
    for r in records:
        result=r.get('postprocessing', {})
        location={k:r.get(k) for k in ('record_id','book_entry_id','dialect_id','pdf_page','printed_page','crop_path','base_fingerprint')}
        if result.get('changes'):
            changes.append(dict(**location,old_value=r['base_value'],new_value=r['postprocessed_value'],
                                changes=result['changes'],layer='derived_postprocessing_not_human_review'))
        for warning in result.get('warnings',[]): warnings.append(dict(**location,**warning))
    for name, rows in [('changes.jsonl',changes),('warnings.jsonl',warnings)]:
        (folder/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
    (folder/'warnings.log').write_text(''.join(f"WARNING {w['code']} {w['record_id']} PDF={w['pdf_page']} {w['fragment']!r} {w['message']}\n" for w in warnings),encoding='utf-8')
    summary=dict(rule_id=PIPELINE,rule_ids=RULE_IDS,records=len(records),changed_cells=len(changes),
                 replacements=sum(len(r['changes']) for r in changes),warnings=len(warnings),
                 replacements_by_rule=dict(collections.Counter(c['rule_id'] for r in changes for c in r['changes'])),
                 warning_codes=dict(collections.Counter(w['code'] for w in warnings)),
                 reference_sha256=hashlib.sha256((ROOT/'data/excel_csv/音系.csv').read_bytes()).hexdigest(),
                 policy='derived defaults only; source base_value/fingerprint and all human revisions unchanged')
    (folder/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return summary


if __name__=='__main__':
    records=[json.loads(s) for s in (ROOT/'data/proof/corpus.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
    print(json.dumps(write_report(attach(records)),ensure_ascii=False))
