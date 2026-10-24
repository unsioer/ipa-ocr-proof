# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
c=[(745,6,1,'nɪ³³nu³³','二读原图i为衬线ɪ形。'),(745,17,1,'ni⁵⁵mo³³nu̪²¹','二读u下为小拱齿化标而非平横，编码仍待人工。'),(745,28,1,'ʔṃ³³ma³³nu̪²¹','二读u下为小拱齿化标。'),(747,17,2,'gu̪¹³','二读u下为小拱齿化标。'),(747,19,1,'bu̪⁵⁵','二读u下为小拱齿化标。'),(747,20,1,'bu̪⁵⁵','二读u下为小拱齿化标。')]
d=dict(reviewer='agent:Codex-LA13',review_date=datetime.now().astimezone().isoformat(),scope='Actual source + overlay + 16 seven-row review sheets initial reading, independent TSV saved then all 16 sheets viewed again; four enlarged page headers checked; tones, marks, blanks and edges checked.',policies=dict(legacy_glyphs='ᴀʌɪɿʅʑʂɣωᴇ',legacy_glyph_message='旧式字形Unicode对应仍待符号册或人工裁定，不凭音系推改。',combining_message='已对原图附标核查，附着与编码仍需人工裁定。'),corrections=[dict(page=p,row=r,column=k,new=v,reason=t) for p,r,k,v,t in c],specific_issues=[dict(page=746,row=16,column=3,code='SOURCE_MISSING_TONE',message='末音节tɕ‘i后未见调值，按原格保留不补。'),dict(page=748,row=12,column=2,code='SOURCE_THREE_DIGIT_TONE',message='原图第一音节333，照录不改33。')],tone_needs_review=[[746,16,3]])
Path('data/ocr/D722_725_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
