# -*- coding: utf-8 -*-
from pathlib import Path
import csv
blocks={461:'''li̱⁵⁵|tʂ‘ɔ̱⁵⁵|n̪ᴀ̱²¹; nd‘ɣ̱²¹
li̱⁵⁵|vᴀ̱⁵⁵|n̪ᴀ̱²¹
||n̪ᴀ̱²¹
pε̱³³||
tʂ‘ə⁵⁵|tʂ‘ə⁵⁵|ŋa³³
(lɑ³³mo⁵⁵) tu¹³|tu¹³vɑ¹³dzr⁵⁵|n̪ɑ³³
pə⁵¹|tɕ‘o⁵¹|niə⁵¹
pɒ³³|pɒ³³|dli³³
tɕ‘iᴀo³³|tɕ‘iᴀo³³|də³³
xɯ³³|xɯ³³tᴀ²¹|ao̱³³
tɕ‘o³³|tɕ‘o³³|ɣε̱²¹
tɕ‘i¹³|bᴀ³³|mε³³dzi̱⁵⁵
pe³³|ŋa⁵⁵|gə²¹
tɕiu¹³|tɕiu¹³|du¹³
pε̱³³|li⁵⁵|də³³
ca³³|ta²¹t‘an⁵⁵py²¹|k‘ɯ³³
|py²¹|k‘ɯ²¹
pɪ̱³³|vε̱⁵⁵|gə̱³³
to³³|to³³|dz̪o³³
tu⁵⁵|tu⁵⁵|t‘o²¹
lɣ⁵³|koe⁵³gᴀ²¹|ʂω⁵⁵
tu³³|tu³³|to⁵⁵
tu³³|tu³³|tu⁵⁵
pa³³|dε³³|dɣ̱³³
tɕ‘e²¹|gɣ²¹ 或 vᴀ²¹ 或 dε³³|dɣ̱³³
li⁵⁵|li⁵⁵|dɣ̱³³
li⁵⁵|li⁵⁵|dɣ³³
|py²¹|k‘ɯ³³''',462:'''kɯ³³|n̪ᴀ̱²¹|t‘i̱²¹|ɦe̱⁵⁵
ʔu³³|n̪ᴀ̱²¹|t‘i̱²¹|hɣ̱⁵⁵
kɯ³³|n̪ᴀ̱²¹|t‘i̱²¹|ɦe̱⁵⁵
kɯ³³|nd‘ɯ̱²¹|p‘i³³|hu̱²¹
kɯ³³|ŋa³³|pi̱³³|ɦə̱¹³
t‘o³³tɕy³³|n̪ɑ³³|t‘ɪ³³|t‘o³³hi¹³
kṵ²¹|niε⁵¹|t‘io⁵¹|xɯ⁵⁵
kɯ⁵⁵|dli³³|dzi̱²¹|hɣ²¹
kɯ̱³³|də³³|pɪ³³|hə⁵⁵
kɯ⁵⁵|do̱³³|tʂi̱³³|xo̱²¹
ku⁵⁵|du̱²²|tsᴀ̃³³|xu̱²¹
kɣ³³|mbiᴀ⁵⁵|tsε¹³|hu¹³
ku⁵⁵|gə²¹|tɕi̱⁵⁵|ɣɯ⁵⁵na²¹
ko⁴⁴|naŋ²¹|ŋdzɔ⁵³|ço⁵³
ku̱³³|də³³|pi³³|xə̱²¹
gɯ²¹te⁵⁵|k‘ɯ³³|pa³³|hø²¹
gɯ²¹|k‘ɯ¹³|pε⁵⁵|xy⁵³
tɕ‘i³³tʂi⁵⁵dzi²¹|gə̱²¹|pi̱²¹|xə²¹
dz̪ɭ²¹|dz̪o³³|tsṵ³³|hi̱²¹
dz̪ɭ²¹|t‘o²¹|tsoŋ⁵⁵|ho̱²¹
tsɪ⁵⁵|dzɪ̱⁵³|ts‘ɔ²¹|hi⁵³
mu⁴⁴ku³³ti³³|to⁵⁵|tɕ‘ε³³|hi⁵⁵
mu³⁵ku³³ti³³|tu⁵⁵|tɕ‘ε³³|hi⁵⁵
kɯ³³|dɣ³³|pi̱³³|xɣ̱²¹
kɯ³³|dɣ̱³³|pi̱³³|xɣ̱²¹
|dɣ̱³³|pi̱³³|xɣ²¹
gɣ³³|dɣ³³|pi³³|xɣ̱²¹
gɯ²¹tε⁵⁵|k‘ɯ³³|pa³³|hy²¹'''}
with Path('data/ocr/D438_441_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for page,block in blocks.items():
  for r,line in enumerate(block.splitlines(),1):
   vals=line.split('|');w.writerow([page,f'{r:02}',*vals,*(['']*(4-len(vals)))])
