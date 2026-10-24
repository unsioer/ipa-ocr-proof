# -*- coding: utf-8 -*-
import json,datetime
from pathlib import Path
b='C313_316'
d={'reviewer':'agent:Codex-A9','review_date':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),'scope':'Actual four source pages and overlays checked; all 16 seven-row review sheets initially viewed; TSV saved then all 16 actually viewed again for cell-by-cell tones, diacritics and source blanks; human verification 0.','policies':{'legacy_glyphs':'ᴀɒɷʅɿɪɬɦʂʑʐɩᴇ','legacy_glyph_message':'旧式及卷曲/衬线字形暂记候选编码，待符号册及人工确认。','combining_message':'可见附标已二读核图；下横/下点/鼻化等具体Unicode和附着仍待人工确认。'},'corrections':[],'specific_issues':[]}
for p,r,c,v,why in [(336,1,4,'ɦᴀ̱⁵⁵ k‘o̱³³','二读小型大写元音下横可见，补记。'),(336,2,4,'ɦᴀ̱⁵⁵ k‘o̱³³','二读元音下横可见。'),(336,3,4,'ɦᴀ̱⁵⁵ ku²¹','二读小型大写元音下横可见。'),(338,1,2,'lo³³ ti³³ li̱²¹','二读末音节i下横可见。'),(338,28,2,'ɑ⁵⁵ n̩²¹ uaŋ³³ taŋ̱³³','二读末鼻尾下短横可见，编码待核。')]:d['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=why))
for p,r,c,code,msg in [(337,1,1,'SMALL_PRINT_VARIANTS','本格极小字双读按原分号保留；首读第二辅音及调值仍需人工核。'),(337,21,3,'LEGACY_VOWEL','卷曲长竖形元音暂记ɩ，送气符位置依原印保留。'),(338,21,1,'LEGACY_OMEGA','omega样元音暂记ɷ，待符号册。'),(338,21,2,'LEGACY_OMEGA','omega样元音暂记ɷ，待符号册。'),(336,26,3,'NO_VOWEL_SOURCE','第二音节原印l后为弯钩形，暂记lɕ，不补元音。'),(336,27,3,'NO_VOWEL_SOURCE','第二音节弯钩形暂记lɕ，候选编码待核。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
