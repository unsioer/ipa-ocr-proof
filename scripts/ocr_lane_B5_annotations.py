# coding: utf-8
from pathlib import Path
import json
p=Path('scripts/ocr_lane_B5.py');s=p.read_text(encoding='utf-8').replace("location='above first source syllable'","location='above source syllables; exact scope unresolved'");p.write_text(s,encoding='utf-8')
for n in [238,249]:
 p=Path(f'data/ocr/pages/p{n:04}/cells.jsonl');rows=[json.loads(s) for s in p.read_text(encoding='utf-8').splitlines()]
 for r in rows:
  for a in r.get('source_annotations',[]):a['location']='above source syllables; exact scope unresolved'
 p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
