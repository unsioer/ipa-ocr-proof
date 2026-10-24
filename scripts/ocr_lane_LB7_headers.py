# -*- coding:utf-8 -*-
from PIL import Image
for n in range(545,549):
 im=Image.open(f'derived/ocr/LB7inspect/p{n}.png');im.crop((40,100,1000,210)).resize((1920,220)).save(f'derived/ocr/LB7inspect/head{n}.png')
