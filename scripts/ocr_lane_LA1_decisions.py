# -*- coding: utf-8 -*-
import json, datetime
from pathlib import Path
d=dict(reviewer='agent:Codex-LA1',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='Actual source and overlay each page, all 16 seven-row sheets initial reading saved independently as TSV; then all 16 sheets viewed again for tones, marks, long readings and source blanks.',policies=dict(legacy_glyphs='ᴀɪɒɛʅɿʑʂɣʉɬʐɴɷωᴇ',legacy_glyph_message='旧式字形已对图，Unicode对应仍待符号册/人工核定。',combining_message='细下横、下点、成音节与鼻化已目视；附着和确切编码仍需符号册/人工核定。'),corrections=[],specific_issues=[],tone_needs_review=[[404,15,2]])
for pg,r,c,why in [(403,6,2,'中节原书为12，照录，不改常用21。'),(404,15,2,'该格没有可见上标调值；不推补。'),(403,19,2,'顶波浪鼻化可见，旧式元音编码仍待核。'),(402,21,2,'原印ω形，暂保ω而不替换为音系元音。'),(404,7,2,'原印撇号位于元音后、调值前，保留来源位置，功能待核。')]:d['specific_issues'].append(dict(page=pg,row=r,column=c,code='SOURCE_GLYPH_OR_TONE_CHECK',message=why))
for pg,r,c,new,why in [(401,6,3,'tɕ‘y³³na³³','二读辨元音为y形，初读ɣ形混淆；具体旧式字形仍待符号册。'),(403,6,3,'p‘o²¹ɬy¹³t‘i¹³','二读辨ɬ后为y形，初读ɣ形混淆。'),(401,24,2,'ni⁵⁵dze²¹','二读末元音为e形，初读ɛ键入不合来源。'),(401,25,2,'n̩i⁵⁵dze²¹','二读末元音为e形，初读ɛ键入不合来源。')]:d['corrections'].append(dict(page=pg,row=r,column=c,new=new,reason=why))
d['specific_issues'].append(dict(page=401,row=6,column=3,code='LEGACY_Y_GAMMA_CHECK',message='Source y-like vowel after aspirated affricate; candidate y versus gamma-shaped legacy form remains uncertain after crop review.'))
Path('data/ocr/D378_381_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
