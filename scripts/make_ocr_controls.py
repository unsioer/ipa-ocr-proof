"""Synthetic ASCII health checks only, separate from the Yi reference set."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

folder=Path(__file__).absolute().parents[1]/'data/local_ocr_benchmarks/calamari-20261109'
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',40)
samples=[]
for i,text in enumerate(['abcdef 12345','hello world','ma na ta']):
    im=Image.new('RGB',(400,70),'white')
    ImageDraw.Draw(im).text((10,5),text,font=font,fill='black')
    path=folder/f'control{i}.png';im.save(path)
    samples.append(dict(record_id=path.stem,image=str(path),image_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
(folder/'controls.json').write_text(json.dumps(samples),encoding='utf-8')
