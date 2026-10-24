# coding: utf-8
import csv
from pathlib import Path
text='''p‘ɣ²¹lɣ³³||ndʐ‘o̠²¹|ndʐ‘o̠²¹p‘u²¹
p‘o²¹du³³||dzu̠²¹|dzu̠²¹p‘u²¹
||ndʐ‘u̠²¹|ndʐ‘u̠²¹p‘u²¹
lɑ̠²¹dzu³³|pɪ³³tɑ³³|ndʐ‘u̠²¹|ndʐ‘u̠²¹po³³dɣ²¹
k‘a̠³³p‘ə⁵⁵|po²¹tɔ⁵⁵|ndʑ‘o³³|ndʑ‘o³³pɔ²¹
tɕ‘u²¹||ndʐe³³|ndʐe³³p‘u²¹
|və̠³³ka⁵⁵|dʐo⁵¹puɪ²¹|dʐo⁵¹fu̠²¹
mɑ³³ɣo²¹mɑ³³|p‘e²¹tɔ²¹|dʐo³³|dʐo³³p‘u²¹
k‘ᴀ³³p‘o⁴⁴|p‘ɪ̠²¹tᴀo⁴⁴|dzu̠³³|dzu̠³³p‘o̠²¹p‘ə̠²¹duɪ²¹³
ᴀ³³ts̠‘o²²po⁵⁵|p‘e̠²¹tᴀ³³|dzu̠³³duɪ²¹|dzu̠³³p‘u²²to²²
tɕɪ³³p‘ɯ²²|p‘i²¹tᴀ̃³³|dzu²²ku̠ɪ³³|dzu²²p‘o²²
k‘u̠⁵⁵p‘u̠³³|vᴀ¹³dɣ²¹|tsu⁵⁵p‘u̠²¹|tsu⁵⁵lu̠³³
lɔ²²p‘ɷ²¹|pe³³ta³⁵|dzo²¹k‘u³³|dzo²¹k‘u³³k‘u³³du²¹
gɣ²¹ta²¹|bɔ⁴⁴tu¹³||ts̠u⁴⁴sɔ⁴⁴
tɕ‘e³³p‘ə²¹|pie̠²¹tᴀ⁵⁵|dzu̠³³po³³|dzu̠³³k‘ᴀ²¹
p‘y⁵⁵||sɑ³³t‘u̠²¹|p‘ɯ⁵⁵du̠⁵⁵
py³³mo³³|tᴀ⁵⁵pε³³|so⁵⁵t‘u̠³³|p‘ɯ⁵⁵du̠²¹
pi̠³³lu³³|ve̠⁵⁵ta²¹kε³³|ɑ⁵⁵du²¹dzo̠³³t‘u²¹|ɑ⁵⁵ɕu²¹p‘u³³du³³
|pin²¹tɑŋ⁵⁵|su³³t‘u̠²¹|p‘ŋ⁵⁵du̠⁵⁵
tun⁵⁵lo¹³||dzo³³su³³|p‘y⁵⁵dɣ⁵⁵
p‘ɣ̠⁵⁵tɣ³³|te³³tsɪ⁵³|sɑ³³|dʐɭ²¹kv̠³³
p‘o³³li⁴⁴||dʐ‘ɔ³³|dʐɔ³³p‘u²¹
p‘o³³li¹³||ndzu̠³³p‘o²¹|ndzu̠³³p‘o²¹du̠³³
tɕ‘e³³bu̠²¹|tᴀ⁵⁵ve̠²¹|dzu³³po³³|dzu³³te³³
tɕ‘e³³p‘ɣ²¹|tᴀ⁵⁵dzu³³|dzo³³po³³|dzo³³k‘ᴀ²¹
tɕ‘ie̠³³p‘ɣ²¹|p‘ε²¹gε³³|dzu³³po³³|dzu̠³³k‘ᴀ²¹t‘ie³³
ts‘er³³bɣ²¹|bie²¹tᴀ⁵⁵|dzu³³bo³³|dzu³³k‘ᴀ²¹
p‘y⁵⁵|pin²¹tɑŋ⁵⁵|sɑ³³t‘u̠²¹|p‘ɯ⁵⁵du̠⁵⁵'''
with Path('data/ocr/C333_336_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for r,l in enumerate(text.splitlines(),1):w.writerow([356,f'{r:02}']+l.split('|'))
