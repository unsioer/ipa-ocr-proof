# -*- coding: utf-8 -*-
"""Contact sheets of source crops; labels show current text, not proposed fixes."""
import json
import argparse
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(__file__).absolute().parents[1]
folder=ROOT/'data/targeted_reviews/pattern-20261112'
parser=argparse.ArgumentParser();parser.add_argument('--batch',default='batch001');args=parser.parse_args()
if not args.batch.isalnum():raise ValueError('invalid batch name')
rows=json.loads((folder/(args.batch+'.json')).read_text(encoding='utf-8'))
out=ROOT/'derived/pattern-review-20261112';out.mkdir(exist_ok=True)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',25)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
for start in range(0,len(rows),12):
    sheet=Image.new('RGB',(1800,1320),'white');draw=ImageDraw.Draw(sheet)
    for k,r in enumerate(rows[start:start+12]):
        x=(k%2)*900;y=(k//2)*220
        label=f"{start+k+1:02} PDF{r['pdf_page']} D{r['dialect_id']} {r['record_id'].split('-t01-')[-1]}"
        draw.text((x+8,y+5),label,fill='black',font=small)
        draw.text((x+8,y+32),r['current_value'],fill='black',font=font)
        im=Image.open(str(ROOT/r['crop_path'])).convert('RGB');scale=min(4,870/im.width,145/im.height)
        im=im.resize((round(im.width*scale),round(im.height*scale)))
        sheet.paste(im,(x+8,y+70));draw.line((x,y+218,x+899,y+218),fill='#999999')
    sheet.save(out/f'{args.batch}-{start//12+1:02}.png')
print(out)
