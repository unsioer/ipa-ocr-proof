# -*- coding: utf-8 -*-
from pathlib import Path
import csv,json
b='D538_541'
s={561:'''tsɣ⁵⁵|ts‘ɯ⁵⁵|tɯ⁵⁵
tsɣ⁵⁵|ts‘ɯ⁵⁵|tɯ⁵⁵
tsε⁵⁵|ts‘ʏ⁵⁵|tʏ⁵⁵
tsɣ⁵⁵|ts‘ɪ⁵⁵|tɯ⁵⁵
ʔə̠⁵⁵|tʂ‘ɯ⁵⁵|tɯ⁵⁵
ts‘ɣ⁵⁵|ts‘y⁵⁵|tɣ⁵⁵
kɯ³³ki³³|tʂu̠¹³|pa⁵¹fu̠⁵¹
dɣ³³|tsu̠²¹|du⁵⁵
tsu̠²¹|tʂuᴀ̃³³|tu̠²¹
do̠³³|tsi⁵⁵|tɯ⁵⁵
tɯ³³|ts‘u²¹|tu⁵⁵
tsu⁵⁵|ts‘u⁵⁵|mbɣ⁵⁵
kω⁵⁵|tsu⁵⁵|tɯ⁵⁵
doŋ¹³|lkaŋ⁴⁴|ʔqu²¹
tie³³|tʂu̠²¹tʂ‘ʅ²¹|kε̠²¹tə²¹
ɡe³³|ʔa³³tsu̠³³|ty²¹
kε¹³||ty²¹
tɕe³³|ts‘ɪ²¹|xu̠³³
tɕi³³|ts‘u̠²¹|ty²¹
kɯ³³|ts‘u̠¹²|tɯ²¹
tɑ³³|zɪ⁵⁵tsɪ⁵³|ɡæ³³tɣ⁵⁵
tsi²¹|ts‘ɪ̠²¹|b‘o²¹
tsi²¹|ts‘ɪ²¹|ti²¹
te³³|tʂ‘ʅ²¹|bɣ²¹
tie³³|ts‘ɪ²¹|tɣ²¹ 或 bɣ²¹
tie³³|tʂ‘ʅ²¹|tɣ²¹
die³³||
tɕᴇ³³|sᴇ¹³|ty²¹''',562:'''fᴀ̠⁵⁵|vɣ⁵⁵|tɕ‘ɔ³³；se³³|bɣ²¹ 或 pɣ³³
fᴀ⁵⁵|vɣ⁵⁵|se³³|bɣ²¹ 或 pɣ³³
fᴀ̠⁵⁵|vε⁵⁵|se³³|
kɯ³³tʂʅ⁵⁵|mɯ⁵⁵|ɦ‘i³³|pɣ³³
tʂɯ⁵⁵|po²¹bə⁵⁵|si⁵⁵|pə⁵⁵
tʂɣ¹³|p‘o¹³|sɣ¹³|pu¹³
kɯ³³tu̠³³|p‘ɯ̠³³mɯ⁵⁵|ɕi³³|bɯ³³
tʂɣ³³|mɯ²¹|hɪ²¹|bɣ³³
tʂær⁴⁴|nə³³|sei⁴⁴|bə²¹
kɯ²²tʂ‘ᴀ³³|p‘u²²no̠³³|si³³|bo³³
tsε³³|nu̠³³|si³³|pɯ³³
tsu̠³³|ʔɣ³³|ku⁵⁵|bu̠³³
ɣa³⁵|no³³|sɪ³³ni⁵⁵|bɑ²¹
ŋɔ⁴⁴|ŋɔ⁴⁴|si¹³|moŋ⁴⁴
k‘ɯ³³tʂer⁵⁵|p‘ᴀ²¹nə³³|ʂə⁵⁵|bə⁵⁵
tsɑ⁵⁵tu̠⁵⁵|la³³fɪ̠²¹|ɕi⁵⁵|c‘e³³
tʂε¹³|vei²¹|sei¹³|k‘y¹³
tɕε³³|və²¹|tɕe²¹|pə³³ 或 p‘ɯ³³
tʂuɑ⁵⁵|ʑy²¹|sɪ⁵⁵|py⁵⁵
tʂuɑ⁵⁵|ɣɯ²¹|sɪ⁵⁵|pɯ⁵⁵
tʂæ³³|zɪ⁵³|sɪ³³|pɣ³³
b‘o⁵⁵|b‘o⁵⁵|si³³|tɣ³³
mbo⁵⁵|mbo⁵⁵|si³³|bo³³
k‘ɯ²¹tɕᴇ⁵⁵|no³³|sɣ⁵⁵lᴀ²¹|bɣ²¹
ɣɣ³³to̠²¹ 或 kε²¹tsε⁵⁵|p‘ᴀ²¹nɣ̠³³|sɣ⁵⁵n̩i⁵⁵|pɣ⁵⁵
k‘ɯ³³tsε⁵⁵|pi̠²¹nɣ³³|sɣ⁵⁵n̩i⁵⁵|tsɣ²¹to²¹
k‘ɣ³³tʂer⁵⁵|p‘ɒ²¹nɣ³³|ɕe⁵⁵|bɣ⁵⁵
ɕy⁵⁵tu̠⁵⁵|vi²¹ts‘ɪ²¹|ɕi⁵⁵|''',563:'''dzɔ²¹|t‘ᴀ̠⁵⁵|tɕi³³
dzɔ²¹|t‘ᴀ⁵⁵|tɕi³³
dzɒ²¹|t‘ᴀ̠⁵⁵|tɕ‘i²¹
k‘ɣ³³|k‘ε³³|ts‘ɪ²¹
pə⁵⁵|t‘a̠¹³|tie³³
pu¹³|ti¹³|tɕi³³
bɯ³³|t‘e⁵⁵|ʑə³³
bɣ³³|ti⁵⁵|dzɒ̠²¹
k‘ə³³ 或 lu̠²¹|ti̠²¹³|tɕ‘ɪ̠²¹
tʂ‘ᴀ̠³³|ti̠⁵⁵|ʑo̠⁵⁵ 或 tɕ‘ɪ̠²¹
tʂ‘ᴀ̠²² 或 kɯ²²|tɪ³³|tɕ‘ɪ̠²¹
bu̠³³|ti¹³|tɕe̠³³ndᴀ¹³
lɯ¹³|t‘o²¹|tɕ‘i²¹
k‘ø⁵³|tie²¹|tɕ‘i²¹
bə⁵⁵|ti⁵⁵|ts‘ɪ²¹
c‘e³³|t‘ɪ̠²¹|tɕ‘i²¹
k‘y¹³|t‘ɪ̠²¹|tɕ‘i²¹
k‘ə³³|t‘e²¹|ts‘i²¹
py⁵⁵|t‘ᴀ²¹|ʂuᴀ³³
pɯ⁵⁵|t‘a²¹|tɕ‘i¹³
pɣ⁵⁵|ti⁵³|tɕ‘i³³
tɣ³³|dʑ‘ε³³|tsɪ³³
bo³³|k‘i³³|tɕi³³
k‘ɣ³³||sa⁵⁵
pɣ⁵⁵ 或 k‘ɣ³³|tie⁵⁵|tɕ‘ɪ̠²¹
tʂo³³k‘ε³³|tie⁵⁵|tɕ‘ɪ̠²¹
tso³³|t‘ᴀ²¹|tɕ‘ɪ̠²¹
k‘u̠³³|tin⁵⁵|tɕ‘i¹³''',564:'''to̠⁵⁵|to̠³³|ŋɔ³³|ŋɡ²¹
tu̠⁵⁵to̠²¹|to̠³³|ŋᴀ⁵⁵|ŋɔ²¹
tu̠⁵⁵|tɒ³³|ŋɒ³³|nd‘ɣ⁵⁵
tɯ²¹|tε³³|ŋo³³|ndz‘ʏ⁵⁵
to̠¹³|nd‘ɔ⁵⁵|ŋo³³|ŋo³³
tie¹³|te¹³|ly¹³|ly¹³ 或 ŋo³³
to⁵⁵|lo⁵¹|ʔo²¹|dʑʅ²¹ka²¹
tɯ⁵⁵|tɯ⁵⁵（si²¹）|ŋo⁵⁵|ŋo⁵⁵
tə⁵⁵|t‘ə̠²¹|ŋo³³|ŋo³³ŋo³³dʑᴀ̠³³
to̠⁵⁵|tᴀ³³|ŋu⁵⁵|nu⁵⁵dε³³dɯ²¹
tɯ̠⁵⁵|tε³³ 或 ɬɯ⁵⁵|mu⁵⁵|ɕᴀ̃²¹lo⁵⁵
bo⁵⁵|te̠³³|sε̠³³|ŋo³³sε̠³³
to⁵⁵|ti³³|ŋɪ⁵⁵|du³⁵lɒ⁵⁵
ti⁵³||ʑu¹³|ɕɑŋ⁵³ʑu¹³
tu²¹|tie³³|ŋᴀ³³|ŋᴀ³³ᴀ⁵⁵du²¹
to²¹|te⁵⁵|ʅ̠⁵⁵|wɑ³³ɣ̠²¹
tu⁵³|tε¹³|li³³|di¹³
po³³|tε̠³³|nə³³|ṃ²¹me³³
to²¹|tu̠ɑ⁵⁵|n̩i⁵⁵|pə³³
pe⁵⁵ta³³ʑi²¹|tiɑ⁵⁵|n̩u⁵⁵|ʑe⁵⁵xe²¹
tɕᴀ³³|ta³³|xɑ³³|tʂ‘ᴀ³³ɣɑ³³ʑi²¹
to⁵⁵|tsɪ³³|k‘a³³|ŋo²¹
tu̠⁵⁵|tsɪ³³|k‘a³³|k‘a³³tɕ‘i³³
tu²¹|ɬɣ²¹|ŋᴀ³³|dɯ³³
tu̠²¹|tie³³|ŋᴀ³³|dɯ²¹die⁵⁵
tu̠²¹|tie³³|ŋᴀ³³|ŋᴀ³³n̩i²¹
du²¹|t‘ɣ²¹|ŋɑn³³|tɣ²¹
to²¹ki⁵⁵|tᴇ⁵⁵|ḷ⁵⁵|k‘u̠³³'''}
with Path(f'data/ocr/{b}_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for p,txt in s.items():
  rows=txt.splitlines();assert len(rows)==28
  for r,line in enumerate(rows,1):
   a=line.split('|');w.writerow([p,f'{r:02}']+a+['']*(4-len(a)))
