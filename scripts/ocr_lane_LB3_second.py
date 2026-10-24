# -*- coding: utf-8 -*-
import csv
from pathlib import Path
rows={465:'''tsᴀ̠²¹|tʂɔ³³|de̠²¹; ʑi⁵⁵
tsᴀ̠²¹|tʂᴀ³³|ʑi⁵⁵
sɯ³³|tʂɒ³³|ko̠²¹
sɪ³³|tʂo³³|t‘ɛ²¹
sɯ³³|tʂo⁵⁵|ʑi⁵⁵
|(dʑo²¹) tʂo¹³|t‘e¹³
ʂu̠²¹|ʐo⁵¹|ʂa⁵¹
ɣɣ̠³³|tʂo³³|hɪ⁵⁵
sɯ³³|tʂo⁴⁴|lᴀo⁴⁴
ɣo̠³³|tʂu³³|tʂɛ²²
su²¹|tɕu³³|t‘ɛ²²
si̠³³|dʑu̠³³tsɒ⁵⁵|miᴀ⁵⁵
ɣə²¹|tsɯ³³|gɷ²¹
çiu⁴⁴|koŋ¹³|k‘ei⁵³
ʐə²¹|tʂᴀ⁵⁵|dzᴀ̠³³
çy²¹|dʐu⁵⁵|la³³
çy²¹|tʂuᴀn³³|gɛ²¹
ʑi³³|tʂɑ̠³³|ko³³
syi²¹|go̠²¹|pie³³
sɯ²¹|ʂau⁵⁵|k‘i̠³³
ɑ³³zɑ³³zɑ³³se³³||p‘ɷ³³
su³³|tɕo³³|po⁵⁵
ndʑɔ³³|tɕo³³|po⁵⁵
|tsa⁵⁵|ko̠²¹
|tsᴀ⁵⁵|ko̠²¹
|tʂᴀ⁵⁵|ko̠²¹
|tsᴀ⁵⁵|p‘ɒ²¹
|ʐɑu²¹|gɯ²¹''',466:'''ni²¹|bɔ⁵⁵|pɔ⁵⁵|bu⁵⁵
ni²¹|bu⁵⁵|pu⁵⁵|bu⁵⁵
n̠i²¹|bɒ⁵⁵|bɒ⁵⁵|by⁵⁵
ṇ²¹|bu⁵⁵|pu⁵⁵|bu⁵⁵
ni²¹|bɯ⁵⁵|bɯ⁵⁵|pɯ⁵⁵
t‘o³³n̠i³³|pɪ⁵⁵|pɪ⁵⁵|bi⁵⁵
nie³³|vu̠²¹|vu̠²¹|lo̠²¹
ni̠²¹|bu²¹|pu⁵⁵|bu²¹
nɛ̠²¹³|bɯ̠²¹|bɯ̠²¹|bɯ̠²¹
nɪ²²|bu²¹|pu⁵⁵|bu²¹
nɪ²²|bu²¹|pu⁵⁵|bu²¹
ts‘ᴀ¹³|bɣ̠²¹|bɣ̠²¹|bɣ̠²¹
ʔɪ̠⁵⁵na²¹|bu³³|pu⁵⁵|bu³³
tie¹³|bɔ⁵³|bɔ⁵³|pi⁴⁴
n̠i²¹|bᴀ⁵⁵|bᴀ⁵⁵|bu²¹
di⁵⁵|vi²¹|vi²¹to³³|vi²¹
ni²¹|dzɪ²¹|dzɪ²¹|dzɪ²¹
di³³|bɯ²¹|pɯ⁵⁵|bɯ²¹
n̠i⁵⁵|bu̠²¹|bu̠²¹|bu̠²¹
n̠i⁵⁵|mɑ²¹|pe⁵⁵mɑ²¹|mɑ²¹
dzo⁵⁵|pɑ²¹|pɑ²¹ɣuɑ³³|my²¹
n̠i³³|ba³³|pu²¹|pu⁴⁴
n̠i³³|ba³³|pɪ²¹|pɪ²¹
ʔu⁵⁵|pa⁵⁵|pa⁵⁵ 或 di²¹|
n̠i²¹|bu²¹|pu²¹|
ʔũ⁵⁵|bu²¹|pᴀ⁵⁵ 或 bu²¹|
n̠i²¹|bu²¹|bu²¹|
di⁵⁵|mɑ⁵⁵|vi²¹|'''}
with Path('data/ocr/D442_445_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,txt in rows.items():
  for r,line in enumerate(txt.splitlines(),1):w.writerow([n,f'{r:02}']+line.split('|')+([''] if n==465 else []))
