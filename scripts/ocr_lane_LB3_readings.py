# -*- coding: utf-8 -*-
import csv
from pathlib import Path
rows={453:'''ŋg‘ɔ²¹|ts‘i̠⁵⁵|tɯ³³; t‘ɯ³³
gᴀ²¹|ts‘i̠⁵⁵|t‘ɯ³³
|ts‘i̠⁵⁵|çy̠⁵⁵
ŋg‘ɔ³³|ts‘ɪ³³|ɬi̠²¹
ŋg‘ɔ²¹|ts‘i̠¹³|pə̠³³
(ʑi²¹) ŋgo¹³|ts‘ɪ¹³|n̠e¹³
tʂʅ⁵¹|tʂo⁵¹|pa²¹
qo²¹|ts‘i²¹|ŋɒ²¹
go̠²¹³|ts‘ei⁵⁵|pᴀ³³
ku²²|ts‘i²¹|ŋᴀ̠²¹
gɯ³³|ts‘i²¹|li̠⁵⁵
(ʑe̠³³) gɒ³³|ts‘ɛ̠⁵⁵|ty¹³
gɯ²¹|tɕ‘i⁴⁴|ʔe̠⁵⁵
xo⁵³|kø⁴⁴|va⁴⁴
gᴀ²¹|ts‘i̠²¹|ɬi̠²¹
tʂ‘i̠²¹|ts‘i̠²¹|
|ku̠²¹|ts‘i²¹
gɑ³³|ts‘i̠²¹|ŋa̠⁵⁵
tʂʅ̠³³|ts‘i̠²¹|ᴀ̃²¹
tʂ‘əu³³|ts‘i̠²¹|ʔa²¹
gɔ³³|ts‘ɪ⁵⁵|ky̠⁵⁵
g‘o³³|ts‘ɪ⁵⁵|ŋo⁵⁵
go³³|tsɪ̠³³|ŋo⁵⁵
ʑi²¹tsɪ²¹|tɕ‘i²¹|ɬi²¹
gᴀ²¹|tɕ‘i²¹|p‘a³³ɬi²¹
gᴀ²¹|tɕi̠²¹|ɬi̠²¹
gɒ²¹|tɕ‘i²¹|ɬi²¹
tʂəu³³|ts‘i²¹|ɣu⁵⁵''',454:'''tᴀ̠²¹|tsɑ̠⁵⁵|ɬə²¹; k‘ə̠²¹|ɬə²¹
tᴀ̠²¹|tsᴀ̠⁵⁵|ɬə²¹|ɬə²¹tʂᴀ³³
tᴀ̠²¹|tsᴀ̠⁵⁵|ɬy³³|ɬy³³ŋe²¹o³³
tʂ‘ɛ²¹||ŋɯ²¹|ɬɛ²¹
tʂ‘ə²¹|tsa̠¹³|ɬə̠³³|ɬə̠³³
tɑ³³|tsɑ¹³|fe³³|ɬy³³fe³³
t‘ɯ̠²¹|vi³³|ʔə³³|ʔə³³tʂɯ³³
t‘e²¹|tse⁵⁵|ŋɯ²¹|ŋɯ²¹
tʂ‘ær²¹|tsᴀ⁵⁵|ŋə̠²¹|ŋə̠²¹
te̠³³|tsɛ̠⁵⁵|vi³³ 或 ŋɯ³³|ŋɯ³³tsɛ³³
ts‘ɛ²¹|tsɪ̠⁵⁵|aɛ²²|aɛ²²lɯ̠²²
ʑᴀ̠³³|ʑᴀ̠³³gɣ¹³lɣ̠²¹|ŋɒ⁵⁵|ŋo⁵⁵
tɕ‘i⁴⁴lɒ⁵⁵|tsɪ⁴⁴|ŋɯ³³|ŋɯ³³ 或 lo²¹
tɕ‘i⁵³|tsi²¹|ve⁴⁴|ça¹³
tʂ‘er²¹|tʂ‘u³³|ɬu̠³³|ɬu³³
tʂ‘ɑ²¹|dzɪ⁵⁵|ŋɑ³³|ŋɑ³³
tʂ‘ɛ²¹|vu¹³|zʅ¹³|zʅ¹³
tɕ‘ɛ²¹|dzɪ³³|li³³|nɑ³³gɑ³³ 或 ŋɑ⁵⁵nɑ³³
py²¹|dzʅ̠⁵⁵|ʔə³³|ŋɑ²¹
pa²¹|dzʅɯ⁵⁵|ŋɑ³³|ŋɑ³³
tʂɛ⁵⁵|zʅ⁵³gɣ⁵³|ly⁵⁵|ly⁵⁵ʂʅ⁵³
tie³³|tsɪ³³|ka³³|ɬi̠³³
tɔ³³|tsɪ³³|hi³³|ŋɛ³³
sɛ²¹|xɣ²¹|ɬɯ̠³³|ɬɯ³³
ts‘ɛ²¹|ti⁵⁵|ɬɯ̠³³|ɬɯ³³
ts‘ɛ²¹|ti⁵⁵|ɬu³³|ɬɯ³³
ts‘er²¹|ti⁵⁵|ɬɣ³³|ɬɣ³³
tɕ‘ɛ²¹|tsɪ⁵⁵|ŋɑ³³|ŋɑ³³'''}
p=Path('data/ocr/D430_433_visual_readings.tsv')
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,txt in rows.items():
  for r,line in enumerate(txt.splitlines(),1):w.writerow([n,f'{r:02}']+line.split('|')+([''] if n==453 else []))
