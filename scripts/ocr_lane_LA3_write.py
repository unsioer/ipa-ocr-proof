# -*- coding: utf-8 -*-
from pathlib import Path
import csv
p=Path('data/ocr/D426_429_visual_readings.tsv')
readings={449:'''t‘ɣ⁵⁵|tɔ̱³³ 或 tə³³|sɣ̱²¹
t‘ɣ³³|tə³³|sɣ̱²¹
t‘o⁵⁵|tɒ³³|se²¹
ndzu̱³³||sɯ³³
ŋj⁵⁵|tə³³|sə̱³³
(ẕi²¹tsɿ²¹) kɪ³³||si³³ŋə̱¹³
k‘ə⁵¹|lɯ¹³|zɔ̱²¹
dzu̱³³ (k‘ɒ³³)|ti⁵⁵|nɒ⁵⁵ (sə³³)
dzu̱³³|tær⁴⁴|sə³³
k‘ᴀ̱³³|k‘ε²²|mo⁵⁵ 或 so̱³³
dzu²²|k‘ɯ²²|mu̱²¹
tɒ¹³||si⁵⁵
kɪ⁵⁵|lu³³|so³³
||pɔ¹³
dzu̱³³|ter⁵⁵|ʂə³³
ku²¹|t‘ṵ⁵⁵|mo³³
kε⁵⁵|t‘ṵ¹³|
cε⁵⁵|t‘u³³|sə̱³³
su³³||
t‘ɯ²¹|kua²¹ 或 ʐɭ⁵⁵|
pe²¹|pe³³|
tɕ‘i²¹|mu²¹|ŋo³³
fu²¹|mu̥²¹|ŋo³³
dzu̱³³|t‘o²¹|sɣ³³
dzu̱³³|t‘o²¹|mo³³ 或 sɣ̱³³
dzu̱³³|tε⁵⁵|mo³³
dzu̱³³|tεr⁵⁵|sɣ³³
ku²¹|tṵ⁵⁵|''',450:'''ni̱⁵⁵|mb‘ə̱²¹|mb‘ə̱²¹|si̱⁵⁵; ŋg‘ɯ̱⁵⁵
k‘ɔ̱²¹|bə̱²¹|bə̱²¹|gu̱⁵⁵
n̪i⁵⁵|||ŋg‘ɤ̱⁵⁵
ṉ²¹|mb‘ε³³|mb‘ε³³|t‘o²¹
ni̱¹³|mb‘ə̱³³|mbə̱³³|t‘ɔ²¹
nɪ¹³|mbɪ³³|mbɪ³³|ŋgə¹³
lɯ¹³||bə⁵¹|to¹³
ti⁵⁵|bɒ³³|bɒ³³|tʂə³³
n̪ɪ⁴⁴|bær³³|bær³³|tᴀ⁵⁵
dzε²¹ 或 ni̱⁵⁵|bᴀ̱³³|bᴀ̱³³|te̱⁵⁵
ni̱⁵⁵|bᴀ²²|bᴀ³³|tɪ̱⁵⁵
ne¹³|bᴀ̱⁵⁵|bᴀ̱⁵⁵|ndzu⁵⁵
pa⁵⁵|be²¹|be²¹|lo⁴⁴
tø⁴⁴|t‘a⁵³|t‘a⁵³|dzoŋ⁴⁴
lə̱²¹|bε̱³³|bε̱³³|tʂ‘ə³³
pɪ̱²¹|ba³³|ba³³|dzi̱²¹
lε¹³|bε⁵⁵|bε⁵⁵|t‘ei⁵⁵
p‘ε³³|p‘a̱³³|ba³³|gu̱²¹
tʂ‘ɭ²¹|t‘u⁵⁵|t‘u⁵⁵|ts‘uᴀ³³
lə¹³|t‘an¹³|pua³³|tʂ‘a³³
p‘æ³³|bæ³³|bæ³³|ts‘e³³
n̪i⁵⁵|b‘iε³³|b‘iε³³|si⁵⁵
hε⁵⁵|gɔ³³|bε³³|gu̱⁵⁵
k‘ε²¹|ba³³|ba³³|ts‘ɣ³³
gᴀ²¹|bε̱³³|bε̱³³|ts‘ɣ̱³³
tε̱²¹k‘ε²¹|bε̱³³|bε̱³³|ts‘ɣ̱³³
k‘εr²¹|bεr³³|bεr³³|ts‘ɣ³³
pi̱²¹|pa³³|pa³³|dzi̱²¹'''}
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for page,block in readings.items():
  for r,line in enumerate(block.splitlines(),1):
   vals=line.split('|');w.writerow([page,f'{r:02}',*vals,*(['']*(4-len(vals)))])
