from pathlib import Path
import json, io
from PIL import Image, ImageDraw, ImageFont
from audit_sources import ROOT, DATA, DERIVED

rows=[json.loads(l) for l in (DATA/'pilot/cells_initial.jsonl').read_text(encoding='utf-8').splitlines()]
fontpath=Path('D:/Users/unsio/miniconda3/Lib/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf')
font=ImageFont.truetype(io.BytesIO(fontpath.read_bytes()),18)
small=ImageFont.truetype(io.BytesIO(fontpath.read_bytes()),13)
folder=DERIVED/'pilot/review_sheets';folder.mkdir(parents=True,exist_ok=True)
for idx,word in enumerate(dict.fromkeys(r['headword_raw'] for r in rows),1):
    subset=[r for r in rows if r['headword_raw']==word]
    sheet=Image.new('RGB',(1200,1960),'#ddd');d=ImageDraw.Draw(sheet)
    for j,r in enumerate(subset):
        x=(j//14)*600;y=(j%14)*140
        d.rectangle((x+1,y+1,x+598,y+138),fill='white')
        d.text((x+6,y+3),f"{r['record_id']} | Excel {r['excel_cell']}",font=small,fill='black')
        im=Image.open(io.BytesIO((ROOT/r['crop_path']).read_bytes())).convert('RGB');im=im.resize((im.width*3,im.height*3));im.thumbnail((580,87));sheet.paste(im,(x+8,y+20))
        raw=r['excel_raw'];size=18
        while d.textlength('Excel: '+raw,font=font)>580 and size>10:
            size-=1;font=ImageFont.truetype(io.BytesIO(fontpath.read_bytes()),size)
        d.text((x+8,y+112),'Excel: '+(raw or '<EMPTY>'),font=font,fill='#004080')
        font=ImageFont.truetype(io.BytesIO(fontpath.read_bytes()),18)
    sheet.save(folder/f'w{idx:02}.png')
print('review sheets',24)
