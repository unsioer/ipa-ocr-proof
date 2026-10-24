# -*- coding: utf-8 -*-
import json,csv,sys
from pathlib import Path
from datetime import datetime,timezone,timedelta
batch=sys.argv[1]
p=Path('data/ocr')
pol={'legacy_glyphs':'ᴀɒɷʅɿɪɬɦʂʑʐɩᴇɴ','legacy_glyph_message':'旧式及卷曲/衬线字形暂记候选编码，待符号册及人工确认。','combining_message':'可见附标已二读核图；下横/齿化/鼻化等Unicode与附着仍待人工确认。'}
d={'reviewer':'agent:Codex-A10','review_date':datetime.now(timezone(timedelta(hours=8))).isoformat(),'scope':'Actual source pages and overlays checked; all seven-row sheets viewed for initial transcription, TSV saved, then all sheets viewed again cell by cell for tones, diacritics, long readings and source blanks. Human verified 0.','policies':pol,'corrections':[],'specific_issues':[],'tone_needs_review':[]}
if batch=='C337_340':
 d['corrections']=[{'page':361,'row':8,'column':2,'new':'sɪ³³se⁵⁵puɯ²¹','reason':'二读首音节元音为衬线大写I形，保留旧式字形疑点。'},{'page':363,'row':26,'column':2,'new':'çie̱²¹pi²¹','reason':'二读首音节e下横可见，补记附标。'}]
 for pg,r,c,msg in [(360,12,4,'末音节n与小型大写元音组合字形不确定，暂录候选待符号册。'),(362,11,2,'末音节元音横划贯穿u样字形，暂记ʉ，需原字形编码确认。'),(363,16,1,'小型大写N样字形及下横编码待符号册。'),(363,16,2,'小型大写N样字形及下横编码待符号册。'),(363,16,3,'小型大写N样字形编码待符号册。')]:d['specific_issues'].append(dict(page=pg,row=r,column=c,code='SOURCE_GLYPH_ENCODING',message=msg))
(p/f'{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
