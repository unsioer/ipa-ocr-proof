# -*- coding: utf-8 -*-
import json,csv
from pathlib import Path
from datetime import datetime
batch='C285_288'
d=dict(reviewer='agent:Codex-C8',review_date=datetime.now().astimezone().isoformat(),scope='Actual source/overlay and all four seven-row sheets per page; first TSV saved before actual second inspection of all 16 sheets. Agent visual review; human_verified=0.',policies=dict(legacy_glyphs='ᴀɪɒɛʅɿʑʂɣʉɬç',legacy_glyph_message='原书旧式元音/卷曲辅音暂按形记录，Unicode对应仍待符号册与人工裁决，非现代音系替换。',combining_message='可见附标已对图，附标类别及编码/附着仍需符号册或人工核验；不归一化原串。'),corrections=[dict(page=311,row=16,column=3,new='mɑ⁵⁵ f[?]y²¹',reason='二读见f形下行弯钩，初读直接编码ʄ缺少充分对应依据；保留f基形及局部疑问等待符号册裁决。')],specific_issues=[dict(page=308,row=1,column=2,code='VOWEL_GLYPH_UNCERTAIN',message='末音节旧式卷曲元音暂记ɣ，需与符号册核定形码。'),dict(page=309,row=1,column=3,code='SMALL_MULTIPLE_READING',message='本格三组分号多读字号很小，已二读对调值；卷曲元音字形对应仍需人工。'),dict(page=311,row=16,column=3,code='LOWER_HOOK_CONSONANT',message='f形字母下钩的独立字母/字体对应未定，初读ʄ不作确定转写。')],tone_needs_review=[])
Path(f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
s=Path('scripts/ocr_lane_C7_finalize.py').read_text(encoding='utf8')
Path('scripts/ocr_lane_C8_finalize.py').write_text(s,encoding='utf8')
