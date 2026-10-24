# coding:utf-8
import json,csv,unicodedata
from pathlib import Path
from datetime import datetime
R=Path(__file__).absolute().parents[1];batch='C349_352'
rows=list(csv.DictReader((R/f'data/ocr/{batch}_visual_readings.tsv').open(encoding='utf-8'),delimiter='\t'))
lookup={(int(x['pdf_page']),int(x['dialect_id'])):x for x in rows}
cor=[]
def change(p,r,c,new,why='二读放大片可见细下横，保留暂定U+0320与原候选；确切附标功能/编码待符号册核定。'):
 cor.append(dict(page=p,row=r,column=c,old=lookup[p,r][f'c{c}'],new=new,reason=why))
change(372,1,4,'do̠⁵⁵ du³³；tɤ̃³³')
change(372,9,4,'tə̃³³') if False else None
change(372,10,2,'t‘u²¹ ne̠³³ si̠³³ to²²')
change(372,11,4,'mɯ̠⁵⁵ tɯ̠⁵⁵')
change(372,12,3,'xu̠³³ ts‘ᴀ⁵⁵')
change(372,19,2,'p‘iɑ²¹ bu̠²¹ su̠³³ du̠⁵⁵')
change(373,25,3,'çi³³ bie̠³³')
change(373,26,3,'çi³³ k‘ɛ³³ bie̠³³')
change(374,7,4,'k‘u̠²¹ sɒ̠³³')
change(374,9,4,'k‘o̠²¹ mo̠²¹')
change(374,12,4,'çe̠³³ mo̠²¹ mi¹³')
change(374,16,4,'be⁵⁵ k‘u̠⁵⁵ ʔn̩²¹ ts‘ɪ³³')
change(374,28,1,'sɪ³³ k‘u̠³³')
change(375,1,3,'dʑo̠²¹ mo̠²¹')
change(375,2,3,'dʑo̠²¹')
change(375,3,3,'dʑo̠²¹')
change(375,3,1,'ŋe̠⁵⁵')
change(375,9,1,'k‘o̠²¹ mo̠²¹')
change(375,10,1,'ni⁵⁵ mu̠³³ zo²¹')
change(375,24,1,'nie̠²¹ tç‘i³³')
change(375,28,1,'k‘u̠²¹ ts‘ɿ⁵⁵')
issues=[]
for p,r,c,msg in [(372,7,1,'首节声门化元音基字与下标需符号册裁决；不凭音系补写。'),(372,16,1,'首节v样基字及下附标需复核。'),(373,4,3,'tɭ送气声母的弯曲竖线样字形与附标归属待核。'),(375,1,2,'首声母ɦ样带横字形暂记，精确编码待符号册；sɯ和pɤ细下横未裁定。'),(375,2,2,'首声母ɦ样带横字形暂记，精确编码待符号册。'),(375,3,2,'首声母ɦ样带横字形暂记，精确编码待符号册。')]:issues.append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_ENCODING',message=msg))
# Every visible small-cap/underlined legacy vowel retains explicit uncertainty.
for x in rows:
 for c in range(1,5):
  v=x[f'c{c}']
  if v and ('ɪ' in v or 'ᴀ' in v or 'ɒ' in v or 'ɿ' in v):
   issues.append(dict(page=int(x['pdf_page']),row=int(x['dialect_id']),column=c,code='LEGACY_VOWEL_AND_FINE_MARKS',message='旧式元音与细下横/下点有可见差异；候选保留，精确Unicode及附着待符号册逐项裁决。'))
d=dict(reviewer='agent:Codex-B9',review_date=datetime.now().astimezone().isoformat(),scope='实际查看四张原页及overlay，全部16张七行片初读；初稿TSV落盘后全部16张再次实际二读，查28行关联/调值/附标/空白/长串。',policies=dict(legacy_glyphs='ᴀɪɒɿʑʔ',legacy_glyph_message='旧式字形暂定编码，待符号册裁决；未凭音系修补。',combining_message='可见附标暂定编码及附着，待符号册复核。'),corrections=cor,specific_issues=issues)
(R/f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
