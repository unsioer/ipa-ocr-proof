# coding: utf-8
from pathlib import Path
import json,datetime
batch='C257_260'
d=dict(reviewer='agent:Codex-A7',review_date=datetime.datetime.now().astimezone().isoformat(),scope='Actual source and overlay checked; all four seven-row sheets read initially, TSV preserved, then all four sheets actually viewed again for second per-cell tone, diacritic and blank check; human verification 0.',policies=dict(legacy_glyphs='ᴀɒɷʅɿɪɬɦʂʑʐ',legacy_glyph_message='旧式/衬线及卷舌字形暂按候选编码，待扫描符号册及人工确认，不按音系改字。',combining_message='可见附标已二读对图；下横/下逗点/下圈等具体Unicode及附着须人工确认。'),corrections=[dict(page=283,row=26,column=1,new='nɛ̱²¹tɕɛ̱²¹xie²¹',reason='二读见tɕ后有ɛ及下横，初读漏元音；编码待核。'),dict(page=283,row=15,column=1,new='n̥e²¹tɕɛ̱²¹xie²¹',reason='二读见tɕ后有ɛ及下横，初读漏元音。')],specific_issues=[])
d['specific_issues']=[dict(page=280,row=7,column=3,code='SOURCE_SINGLE_TONE',message='原图末调只见单个上标2，照录，不补21；调值需复核。')]+[dict(page=p,row=r,column=c,code='LEGACY_OMEGA',message='原印omega样字形暂用ɷ，Unicode待符号册核定。') for p,r,c in [(280,21,3),(280,21,4),(282,21,1),(283,21,1)]]
d['tone_needs_review']=['yndy2016-p0280-t01-r07-c03']
Path(f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
