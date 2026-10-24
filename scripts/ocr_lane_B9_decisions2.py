# coding:utf-8
import json,csv
from pathlib import Path
from datetime import datetime
R=Path(__file__).absolute().parents[1];batch='C357_360'
rows=list(csv.DictReader((R/f'data/ocr/{batch}_visual_readings.tsv').open(encoding='utf-8'),delimiter='\t'));lookup={(int(x['pdf_page']),int(x['dialect_id'])):x for x in rows};cor=[];issues=[]
def change(p,r,c,new,reason='二读可见细下横/下点，暂定编码保留；符号册待核。'):
 old=lookup[p,r][f'c{c}'];assert old!=new;cor.append(dict(page=p,row=r,column=c,old=old,new=new,reason=reason))
change(380,1,1,'t‘ɔ²¹ ʑi³³ dʑi³³ bo̠³⁵')
change(380,1,2,'t‘u³³ bo̠³³')
change(380,2,1,'dʑi³³ bo̠³⁴')
change(380,2,2,'t‘u³³ bo̠³³')
change(380,7,2,'su̠³³ bə³³')
change(380,7,3,'mi̠³³ k‘a⁵⁵')
change(380,7,4,'mi̠³³ k‘a⁵⁵')
change(380,9,2,'t‘ɯ̠²¹ z̠ɪ²¹ m̩²¹')
change(380,12,3,'me̠³³ ʑe̠³³')
change(380,16,2,'tu̠³⁵ lɑ²¹ bɯ⁵⁵')
change(380,20,4,'hi⁵⁵ k‘u̠³³ t‘əu¹³ lu̠⁵⁵')
change(380,23,4,'dz̠u̠³³ gu³³ pu³³ lu³³')
change(381,7,1,'fu̠²¹')
change(381,7,3,'nu̠³³ z̠a⁵⁵')
change(381,9,3,'ᴀ̠²¹ zɪ³³ bɯ̠²¹')
change(381,14,1,'i̠⁴⁴ p‘o⁴⁴')
change(381,19,1,'p‘u̠²¹')
change(381,19,2,'xɯ⁵⁵ piɑ³³ bu̠³³')
change(381,20,1,'p‘u̠²¹')
change(382,7,1,'ʔa̠²¹ fu̠²¹')
change(382,7,2,'ʔa̠²¹ fu̠²¹')
change(382,9,3,'tu̠²¹ z̠ɪ³³')
change(382,9,4,'sɪ⁴⁴ su̠²¹')
change(382,23,4,'bu̠³³ ma³³')
change(383,7,1,'sɿ²¹ pɯ̠²¹')
change(383,7,3,'do̠²¹ k‘u̠²¹')
change(383,8,1,'sɪ⁵⁵ pɯ̠²¹')
change(383,9,1,'sɪ⁴⁴ su̠²¹')
change(383,9,2,'bə̠²¹³ ko³³')
change(383,9,3,'ku̠²¹³ sɪ²¹³')
change(383,11,2,'sᴀ⁵⁵ mɪ²¹ ᴀ³³ lɯ̠²¹ li⁵⁵')
change(383,12,2,'lɤ̠²¹ mɛ̠³³')
change(383,15,1,'su̠³³')
change(383,16,2,'ɣɑ³³ c‘ɤ⁵⁵ k‘u̠²¹')
for p,r,c,msg in [(380,1,4,'ɦ样首声母带横字形暂定，非普通h；需符号册裁定。'),(380,2,4,'ɦ样首声母编码待核。'),(380,3,4,'ɦ样首声母编码待核。'),(380,19,1,'z后上升钩形/声门形记作ʔ，精确字形及位置待核。'),(382,5,3,'带横h样字形暂记ɦ；需符号册裁定。'),(382,21,1,'闭合圆形元音暂记ɷ，Unicode待核。'),(383,1,3,'故事首行六音节及分号已对图；末节的塞擦音基字与旧式元音仍待编码。')]:issues.append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_ENCODING',message=msg))
for x in rows:
 for c in range(1,5):
  v=x[f'c{c}']
  if v and any(a in v for a in 'ɪᴀɒɿʑ'):
   issues.append(dict(page=int(x['pdf_page']),row=int(x['dialect_id']),column=c,code='LEGACY_VOWEL_AND_FINE_MARKS',message='旧式元音/辅音及细下横、下点编码和附着待符号册裁定，候选保留。'))
d=dict(reviewer='agent:Codex-B9',review_date=datetime.now().astimezone().isoformat(),scope='实际查看四张原页及overlay、全部16张七行片初读；初稿TSV落盘后全部16张再次实际二读查28行/调值/附标/空白/长串。',policies=dict(legacy_glyphs='ᴀɪɒɿʑʔɦɷ',legacy_glyph_message='旧式字形暂定编码，待符号册裁决，不凭音系补写。',combining_message='可见附标暂定编码及附着，待符号册复核。'),corrections=cor,specific_issues=issues)
(R/f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
