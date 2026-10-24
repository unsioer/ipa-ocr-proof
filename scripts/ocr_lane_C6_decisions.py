# coding:utf-8
from pathlib import Path
from datetime import datetime,timezone,timedelta
import json
R=Path(__file__).absolute().parents[1]
def create(batch,pages):
 d=json.loads((R/'data/ocr/C225_228_review_decisions.json').read_text(encoding='utf-8'))
 d.update(reviewer='agent:Codex-C6-multimodal',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),layout={str(p):'verified' for p in pages},corrections=[],specific_issues=[],tone_needs_review=[],source_annotations={})
 d['scope']='Actual source, overlay and all four seven-row review sheets visually inspected; initial TSV saved before actual second inspection of every review sheet; tones, blanks, glyphs, diacritics and cell edges checked; unresolved encoding retained; human review 0.'
 d['policies']['legacy_glyphs']='ᴀɒɷɪʌʉʑʅɿ'
 d['policies']['legacy_glyph_message']='旧式字形暂用可见候选编码，需符号册/人工核对，未凭音系替换。'
 d['policies']['combining_message']='下附标/鼻化等已目视定位；具体字形与Unicode对应仍待符号册或人工复核。NFD仅检测，不改原串。'
 return d
def arc(d,p,r,c,target):
 rid=f'yndy2016-p{p:04}-t01-r{r:02}-c{c:02}'
 d['source_annotations'][rid]=[dict(kind='unencoded_upper_arc',target=target,description='原书可见独立上弧形记号，语义和Unicode未定，保留图证。')]
 d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_UPPER_ARC',message='原书上弧另存source_annotations，需人工。'))
def write(batch,d):
 (R/f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
 d=create('C233_236',range(256,260));arc(d,256,15,4,'ni⁵⁵p‘o²¹');arc(d,257,16,2,'fi²¹')
 d['corrections']=[dict(page=256,row=1,column=2,new='ndz‘ɔ³³ zo³³',reason='noop')] if False else []
 write('C233_236',d)
