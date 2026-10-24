# -*- coding: utf-8 -*-
from pathlib import Path
import csv
blocks={463:'''ɦe̱⁵⁵|ɖu³³|z̪i²¹gɯ⁵⁵
ɦɣ⁵⁵|tɕ‘ᴀ̃⁵⁵|z̪i²¹gu⁵⁵
ɦe̱⁵⁵|tɕ‘ᴀ̃⁵⁵|gɯ⁵⁵
ɦɯ̱²¹|tʂɭ³³|gu⁵⁵
ɦə̱¹³|gɔ²¹|z̪i²¹gɯ⁵⁵
t‘o³³hi¹³||z̪i²¹gɣ⁵⁵
xɯ⁵⁵|t‘io⁵¹|ʔə⁵¹dzi̱⁵¹də⁵¹
hɣ²¹|dzi̱²¹|ɬɪ³³
hə⁵⁵|gᴀo̱²¹|z̪i²¹də³³
xo̱⁵⁵|xᴀ²¹|z̪i³³ko̱⁵⁵
xɯ⁵⁵|xᴀ²²|zi̱²²bɯ²²k‘o²¹ko³³
hu¹³|gɣ¹³|z̪e̱³³gɣ¹³
ɣɯ¹³ma²¹|tɕi̱⁵⁵|z̪i²¹gɒ³³bu¹³
ço⁵³|ka⁵³|ɔ⁴⁴naŋ²¹li⁴⁴
xə̱²¹|kᴀ²¹|z̪i²¹z̪e²¹gə²¹
hø²¹|z̪e⁵⁵|fy²¹
xy⁵³|tɕ‘iᴀ⁵³|
xə̱²¹ 或 xə⁵⁵|kɑ³³|gɯ²¹
hi̱²¹|pie²¹|ᴀ⁵⁵dz̪ᴀ²¹lɑ²¹
gɑ⁵⁵hyo²¹|tɕ‘a⁵⁵|gɯ²¹
hi³³hʌ³³|dz̪ʌ³³|z̪i²¹gω³³
hi⁵⁵|tɕ‘ε³³|zɪ³³g‘u⁴⁴
tsu³³|tɕ‘ε³³|gu²¹
xɣ̱²¹to̱²¹|kᴀ²¹|gɣ²¹
xɣ̱²¹|kᴀ²¹|gɣ³³
xɣ̱²¹|kᴀ²¹|z̪i²¹gɯ²¹
xɣ̱²¹|kɒ²¹|gɣ²¹
hy²¹|pa³³|k‘ɯ³³''',464:'''dzɔ̱³³|tsɔ̱³³|sɯ³³|tɔ⁵⁵ 或 z̪ᴀ²¹
dzɔ̱³³|tsɔ̱³³|sɯ³³|tɔ⁵⁵
dzɒ³³|dzɒ³³|sɯ³³|sɯ³³
dzε³³|tsε³³|tsɪ|tsɪ³³
dzə³³|tsə³³|sɯ³³|sɯ³³
dzε³³|tsε³³|sɣ³³|du³³dɪ¹³ɣu³³ 或 sɣ³³bɑ⁵⁵
dz̪ə²¹|dz̪ə²¹|ʂɯ²¹|ʂɯ²¹
ni²¹|ni²¹|ɣɣ̱³³|ɣɣ̱³³
dzæ̱r²¹³|dzæ̱r²¹³|sɯ³³|sɯ³³
dzε²¹ 或 dzᴀ²¹|tsε⁵⁵ 或 tsᴀ⁵⁵|ɣo̱³³|ɣo̱³³
dzε²¹|tsε⁵⁵|su²¹|z̪ɯ²²
dzi̱¹³|dzi̱¹³|si̱³³|dze̱³³no³³
dz̪ɪ⁴⁴|dz̪ɪ⁵⁵|ɣə²¹|ɣə²¹
k‘ui²¹|k‘ui²¹|çiu⁴⁴|çiu⁴⁴
dz̪e³³|dz̪e³³|z̪ə²¹|z̪ə²¹
dzε²¹|dzε³³to³³|çy²¹|zi⁵⁵wu⁵⁵
dzε²¹|dzε²¹|çy²¹|çy²¹
dzε²¹|dzε²¹|z̪i³³|z̪ɑ³³
dzuɑ²¹|dzuɑ²¹|syi²¹|z̪i⁵⁵
dz̪ɑ²¹|ta³³dz̪ɑ²¹|sɯ²¹|sɯ²¹dzɑ¹³
dzæ²¹|mv̱⁵³dzæ³³|se⁵³|se⁵³gʌ²¹
dzɪ³³|tsɪ³³|su³³|z̪a³³
dzɪ³³|tsɪ³³|ga³⁵ʂu³³|z̪a³³
dzε³³|dzε³³te³³|sɣ³³|sɣ³³
dzε³³|dzε³³|sɣ⁵⁵|sɣ³³
dzε³³|dzε³³|sɣ³³|lɣ²¹
tsεr³³|tsεr³³|sɣ³³|sɣ³³
dz̪ε²¹|dz̪ε²¹|çy²¹|z̪i⁵⁵'''}
with Path('data/ocr/D438_441_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for page,block in blocks.items():
  for r,line in enumerate(block.splitlines(),1):
   vals=line.split('|');w.writerow([page,f'{r:02}',*vals,*(['']*(4-len(vals)))])
