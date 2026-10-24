# -*- coding:utf-8 -*-
from PIL import Image
from pathlib import Path
for rid in ['yndy2016-p0548-t01-r04-c03','yndy2016-p0548-t01-r04-c04','yndy2016-p0546-t01-r13-c03','yndy2016-p0548-t01-r25-c01']:
 im=Image.open(f'derived/ocr/p{rid[10:14]}/crops/{rid}.png');im.resize((im.width*5,im.height*5)).save(f'derived/ocr/LB7inspect/{rid}.png')
