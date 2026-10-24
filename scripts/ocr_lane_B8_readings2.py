# coding: utf-8
import csv
from pathlib import Path
text='''mu³³ts̠ᴀ̠²¹mɑ³³|mu³³n̠ε̠⁵⁵kɣ²¹；mu³³n̠ε⁵⁵do³³|mu³³ts̠ᴀ²¹ɣu³³
mu³³ts̠ᴀ̠²¹||mu³³lo̠²¹t‘u³³
mu³³ts̠ᴀ̠²¹ɣu³³||mu³³ts̠‘ᴀ̠³³ɣu³³
ts̠ɑ̠³³||
||
mu³³ts̠ɑ³³me³³|mu³³n̠ɣ²¹dɣ⁵⁵|mu³³ts̠ɑ³³ɣu³³
||
mu⁵⁵tɕε³³|mu⁵⁵ni⁵⁵du²¹|mu⁵⁵lo²¹t‘o³³
mo³³n̠ɪ⁵⁵ts̠ᴀ³³|mo³³n̠ɪ⁵⁵t‘ə̠²¹|mo³³lõ̠²¹t‘ei³³
sε²²tɕε̠³³|mo²¹lo²¹du̠³³|mo²¹o⁵⁵guɪ³³tɕε̠³³
sε²²ts̠o²²|mo²¹n̠ɪ²¹ko²¹xuɪ²²|mo²¹lo̠²¹t‘u̠ɪ²²
mu¹³pi⁵⁵|ts̠ɑ²¹|
mɪ¹³tsa³³|liɔ³⁵pɔ²²|ʔɔ⁵⁵lɔ³³mu⁴⁴lo²¹t‘o⁴⁴
|moŋ²¹liɑ¹³bu⁴⁴|moŋ²¹ma²¹s̠u⁵³
mo³³tɕε³³|mo³³n̠ε̠²¹t‘ə³³|
pa²¹tɕɪ³³pa³³ts̠u³³||pa²¹tɕɪ³³
||
mu²¹tɕε³³|liu̠⁵⁵pə²¹|ts̠o³³pi̠³³
nu⁵⁵gɑ⁵⁵hyu³³||
a⁵⁵na³³mu̠²¹p‘ɑ³³ts̠u³³|a⁵⁵na³³mu²¹lau⁵⁵ku³³sɪ²¹|a⁵⁵na³³mu̠²¹loŋ¹³t‘oŋ³³
p‘æ³³so²¹|zɷ²¹dzo²¹|mv̠³³bɣ³³dzo²¹
mu³³ts̠ε³³tɕi³³po²¹||mu³³ts̠ε³³
mu³³ts̠o³³|mu³³li³³to³³|mu³³ts̠o³³
mo³³tɕε̠²¹||mo³³n̠ε³³tso³³
mo³³tɕε³³||mo³³lo̠²¹t‘ɣ³³
mo³³tɕie̠³³||mo³³lo̠²¹t‘o³³
mo³³tsᴀ³³||mo³³lo̠²¹t‘o³³
ɑ⁵⁵mu²¹ɕi³³pɑ³³tɕε³³||ɑ⁵⁵ṃ²¹pa²¹tɕɣ⁵⁵'''
with Path('data/ocr/C325_328_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,l in enumerate(text.splitlines(),1):w.writerow([349,f'{r:02}']+l.split('|')+[''])
