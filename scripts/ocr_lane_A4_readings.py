# -*- coding: utf-8 -*-
import csv
from pathlib import Path
readings={220:'''ʔɯ³³|ɣu²¹|ɣu²¹ mo̠²¹|ɣu²¹ zo³³
ʔu̠²¹ di²¹|ɣu²¹|ɣu²¹ mo̠²¹|ɣu²¹ zo³³
ʔɯ³³|ɣu²¹|ɣu²¹ mo̠²¹|ɣu²¹ ts‘ɣ³³
|(h‘ɪ²¹) ɣɯ²¹|(h‘ɪ²¹) ɣɯ²¹ ṃ²¹|(h‘ɪ²¹) ɣɯ²¹ zu³³
ʔə⁵⁵|ɣɯ²¹|ɣɯ²¹ pə²¹|ɣɯ²¹ zu³³
|tɕy³³ lo³³|tɕy³³ lo³³ tɕ‘y¹³|tɕy³³ lo³³ ts‘e¹³
|vu̠³³ tʂᴅ³³|vu̠³³ tʂᴅ³³ mᴅ³³|vu̠³³ tʂᴅ³³ za̠²¹
tʂi³³|u̠²¹ 或 vu̠³³|u²¹ z̠ɛ²¹ mɑ³³|u²¹ nɛ⁵⁵ zᴅ²¹
dɛ̠²¹ ɬu̠²¹|ɣɯ̠²¹³|ɣɯ̠²¹³ m̠²¹|ɣɯ̠²¹³ zɪ³³
i³³ fu⁵⁵ zo²¹|ɣᴅ²² mᴀ³³|ɣo²²mᴀ³³bi²¹tᴀ²¹mo³³|ɣo²² zo²¹
z̠o³³ lɪ²²|ɣo²²|ɣo²² ɣɛ²¹|ɣo²² ŋɛ³³
|vu³³|vu³³ z̠i¹³|vu³³ zo¹³
fu⁵⁵|vu²¹|vu²¹ na²¹ mᴅ³³|vu²¹ tɕ‘ɪ²¹ ᴅ⁴⁴
|se⁵³|se⁵³ du¹³|se⁵³ia⁴⁴
|vu²¹|vu²¹mer⁵³mo²¹|vu²¹ tʂ‘er⁵⁵ler⁵⁵
di⁵⁵|(hɪ²¹) vu̠⁵⁵||
di¹³|(xei⁵⁵) vu³³|(xei⁵⁵) vu³³ mo³³|(xei⁵⁵) vu³³zo²¹
di³³ li³³|(xɪ²¹) vu³³|(xɪ²¹) vu³³mo³³|(xɪ²¹) vu³³ts‘ɪ³³
|vu⁵⁵|vu⁵⁵ nɑ²¹|vu⁵⁵ ʔiɑ⁵⁵
z̠au³³ tsɪ³³|vu̠⁵⁵|vu̠⁵⁵ ɣuɑ²¹|vu⁵⁵ ʔiɑ⁵⁵
le³³ dɣ³³|ɣv̠⁵³|ɣv̠²¹ ɣæ³³|ɣv̠²¹ zɑ³³
vu̠³³|vu³³|vu³³ mo⁴⁴|vu⁴⁴ zɣ³³
vu̠³³|vu³³|vu³³ mo²¹|vu³³ zɣ³³
ɣɯ²¹sɛ³³|ɣu²¹|ɣu³³mo²¹|ɣu³³zo³³
ʔɣ³³zo³³|vu²¹|vu²¹mo²¹|xu²¹zo³³
ʔɣ³³z̠o³³|vu²¹|vu²¹mɛ³³mo²¹|vu²¹sz̠o³³
ʔɣ³³zo³³|vu²¹|vu²¹nᴀ³³mo²¹|vu²¹tser⁵⁵zo³³
di⁵⁵ɕɛ²¹|ɕi̠²¹ɣu⁵⁵||''',221:'''ni̠²¹; n̠i̠²¹mo̠²¹|ni̠²¹ mo̠²¹|sɪ⁵⁵
ni̠²¹|ni̠²¹ mo̠²¹|sɚ⁵⁵
n̠i̠²¹ mo̠²¹|n̠i̠²¹ mo̠²¹|sɪ⁵⁵
ṇ³³|ṇ³³ mu²¹|sɛ⁵⁵
ni̠³³|ni̠³³|sɚ⁵⁵
nɪ²¹ mo²¹|nɪ²¹ mo²¹|se⁵⁵
ṇ⁵¹ ma⁵¹|ṇ⁵¹ma⁵¹k‘u⁵¹|kɚ³³
ni³³|ni³³ mɑ³³|si²¹
n̠ɪ³³ m̠²¹|n̠ɪ³³ m̠²¹|ᴀ̠²¹ sæ̠²¹³
ni̠³¹ mo³³|ni̠³¹ mo³³|i³¹ kɛ³³ 或 si⁵⁵
ni̠³³ mo²²|ni̠³³ mo²²|ts‘u²¹ sɛ²¹
ni³⁴ mo³³||sᴀ̠³³
ni̠³³|ni̠³³ mᴅ³³|ka⁴⁴
ni⁵³|ni³⁵ tʂu¹³|ka⁴⁴
n̠i̠³³|n̠i̠³³ mo²¹|ʂer²¹
ʔm̠²¹ ma²¹|ʔm̠²¹ ma²¹|sɪ²¹ tse⁵⁵
ni⁵⁵ mo²¹|ni⁵⁵ mo²¹|sɪ³³ tse⁵⁵
ni̠³³ mo³³|sɪ²¹t‘ɑ²¹bu̠ɯ̠²¹mo³³|sɪ²¹ t‘ɑ²¹
nie³³|nie³³ mu³³|xu²¹ sɪ²¹
ni̠³³ mu³³|ni̠³³ mu³³|kan³³
nɣ⁵³ mɣ⁵⁵|nɣ⁵³ mɣ⁵⁵|sɪ³³ pæ³³
n̠i³³ mo²¹|n̠i³³ mo²¹|si²¹
hɛ³³ ma⁵⁵|hɛ³³ ma⁵⁵|si²¹
ni³³|ni³³mo²¹|ts‘ɪ²¹sɛ²¹
n̠i̠³³|n̠i̠³³mo²¹|sɛ²¹
nie̠³³|tʂ‘ʅ²¹mo²¹pɣ²¹|sɛ²¹
n̠i³³|n̠i³³mo²¹|ser²¹
ʔm³³mɑ³³|ʔm³³mɑ³³|dzɪ²¹sɪ²¹'''}
p=Path('data/ocr/C197_200_visual_readings.tsv')
with p.open('w',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for page,s in readings.items():
  for i,l in enumerate(s.splitlines(),1):w.writerow([page,i]+(l.split('|')+['']*4)[:4])
