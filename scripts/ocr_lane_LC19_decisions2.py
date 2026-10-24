# -*- coding: utf-8 -*-
import json,datetime,io
from pathlib import Path
from PIL import Image,ImageDraw
p=Path('data/ocr'); b='D786_789'
d=json.loads((p/'D774_777_review_decisions.json').read_text(encoding='utf8'))
d['review_date']=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
d['corrections']=[dict(page=811,row=21,column=3,new='æ³³mv̠³³pi⁵⁵',reason='二读补元音v下横，初稿漏录；编码仍待人工核查。'),dict(page=812,row=28,column=4,new='ɑ²¹ɑŋ³³mɑ⁵⁵',reason='二读完整核首音节末鼻音，初稿已同形')][:1]
d['specific_issues']=[dict(page=810,row=1,column=3,code='SOURCE_TEXT_OVERFLOW',message='原书长串越过右格线，切片末调33需结合原页/相邻格；整串按原页录入。'),dict(page=811,row=2,column=2,code='SOURCE_TONE_12',message='原印首调12照录，疑排印问题不自动改为21。'),dict(page=809,row=13,column=2,code='SOURCE_TONE_34',message='原印首调34照录，待核。'),dict(page=810,row=13,column=2,code='SOURCE_TONE_34',message='原印首调34照录，待核。'),dict(page=809,row=9,column=1,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。'),dict(page=810,row=5,column=4,code='SOURCE_APOSTROPHE_AFTER_VOWEL',message='元音后有小撇号形，原貌保留，含义/编码未定。')]
d['tone_needs_review']=[[811,2,2],[809,13,2],[810,13,2]]
(p/f'{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
for n in range(809,813):
 f=Path(f'derived/ocr/p{n:04}');im=Image.open(io.BytesIO((f/'source.png').read_bytes()));im.crop((0,100,im.width,217)).resize((im.width*2,234)).save(f/'header.png')
# Two-column review needs a wider panel to retain the whole source cell.
n=809;f=Path(f'derived/ocr/p{n:04}');cells=[json.loads(x) for x in Path('data/ocr/pages/p0809/cells_initial.jsonl').read_text(encoding='utf8').splitlines()];im=Image.open(io.BytesIO((f/'source.png').read_bytes()));width=760;height=150
for st in [1,8,15,22]:
 sheet=Image.new('RGB',(2*width,7*height),'#eeeeee');sd=ImageDraw.Draw(sheet)
 for r in cells:
  row=int(r['dialect_id']);c=r['word_column']
  if st<=row<st+7:
   crop=im.crop(r['bbox_image']);crop=crop.resize((crop.width*2,crop.height*2));x=(c-1)*width;y=(row-st)*height;sheet.paste(crop,(x,y+20));sd.text((x+5,y+3),f'p809 r{row:02} c{c}',fill='black')
 sheet.save(f/f'review-{st:02}.png')
