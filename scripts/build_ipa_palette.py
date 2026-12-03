"""Build IPA input buttons from the maintained reference CSV."""
import hashlib
import json
import unicodedata as ud
from pathlib import Path

from parse_phonology import inventory
from postprocess_ipa import RHOTIC_SCHWA, rhotic_schwa_replacement

ROOT = Path(__file__).absolute().parents[1]


def build(root=ROOT):
    path = root/'data/excel_csv/音系.csv'
    rules = json.loads((root/'data/phonology_rules.json').read_text(encoding='utf-8'))
    _, entries, _ = inventory(path, rules)
    for entry in entries:
        value = entry['symbol'].replace('\u0331','\u0320')
        entry['palette_symbol'] = RHOTIC_SCHWA.sub(lambda match: rhotic_schwa_replacement(match.group()), value)
    symbols = {e['palette_symbol'] for e in entries}
    letters = sorted({c for s in symbols for c in s if not c.isascii() and ud.category(c).startswith('L')})
    marks = sorted({c for s in symbols for c in s if ud.category(c).startswith('M')})
    # Include existing editing aids as well as every mark actually in the reference.
    marks = list(dict.fromkeys([*marks, '\u0329', '\u0323', '\u0330']))
    mark_labels = {'\u0303':'鼻化，如 ã', '\u0320':'下横线，如 a̠', '\u0325':'下圈，如 m̥',
                   '\u0327':'下加软音符，如 o̧', '\u032a':'齿化附标，如 u̪', '\u0329':'成音节附标，如 m̩',
                   '\u0323':'下点，如 ṿ', '\u0330':'下波浪线，如 a̰', '˞':'儿化钩，置于元音后'}
    def item(value):
        return dict(value=value, names=' + '.join(ud.name(c, 'UNKNOWN') for c in value),
                    **(dict(label=mark_labels[value]) if value in mark_labels else {}))
    groups = [dict(id='letters', label='字母', items=[item(s) for s in letters])]
    for kind, label in [('onsets', '声母组合'), ('rhymes', '韵母组合')]:
        values = sorted({e['palette_symbol'] for e in entries if e['kind']==kind and not e['palette_symbol'].isascii()})
        groups.append(dict(id=kind, label=label, items=[item(s) for s in values]))
    groups.append(dict(id='marks', label='附标', items=[item(s) for s in marks]+[item('˞')]))
    return dict(source=path.relative_to(root).as_posix(), source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                note='参考音系表输入候选，U+0331用U+0320表示，儿化央元音用ɚ表示；不表示已经对图审定。', groups=groups)


def write_palette(root=ROOT):
    data = build(root)
    (root/'proof/ipa-symbols.js').write_text('window.IPA_PALETTE = '+json.dumps(data, ensure_ascii=False, indent=2)+';\n', encoding='utf-8')
    return data


if __name__ == '__main__':
    data = write_palette()
    print(json.dumps({g['label']: len(g['items']) for g in data['groups']}, ensure_ascii=False))
