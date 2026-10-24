# -*- coding:utf-8 -*-
from pathlib import Path
import csv
s='''dʐɔ³³ 或 zɔ²¹（被动态）|xo³³；gu²¹；o⁵⁵|ŋɔ⁵⁵
dʐɔ³³|gu²¹|ŋɔ⁵⁵
zɔ²¹|o³³|ɣo³³
tu³³|lɔ³⁵|tε²¹no̠²¹
|nɔ⁵⁵|nɔ̠¹³
dzɣ⁵⁵|ɣu³³|ŋo̠⁵⁵
ŋə³³|lɔ³³|ma²¹dʐu³³
tʂo²¹|xɔ³³|kɔ²¹xɔ³³
tu³³|xuᴀ⁴⁴|kɯ⁴⁴
ʂᴀ³³|xuᴀ²²|no⁵⁵
lo⁵⁵|ɣuᴀ²²|ko³³
nε³³|gᴀ⁴⁴|miᴀ³³
|pi⁵⁵a³³|dʑi²¹nɯ⁵⁵
zu⁴⁴|zɔ¹³|zi¹³
tʂ‘u³³|uᴀ³⁵|ko⁵⁵
dʐɑ³³||pe⁵⁵
m³³|lᴀ²¹|ko⁵⁵
to⁵⁵|gɑ³³|ɣɑ³³
|dʑiɑ³³ᴀ⁵⁵|tsɑ³³
lɑ²¹|ŋ²¹dʐɑ⁵⁵|zɑ¹³
dʐʌ⁵³||ne³³dzo²¹
|sa⁵⁵|o³³
ndɔ³³|ɣo³⁵|dzo²¹
ts‘u³³|xo²¹uᴀ³³|fε⁵⁵
die⁵⁵|uᴀ³³|ko⁵⁵
dzɣ³³|xo²¹lᴀ³³|vε⁵⁵
ts‘u³³|xo²¹lᴀ³³|gɣ²¹
lɑ²¹||pε⁵⁵ɑ⁵⁵'''
with Path('data/ocr/D806_808_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([831,f'{i:02}',*l.split('|'),''])
