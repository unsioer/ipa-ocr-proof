# -*- coding: utf-8 -*-
import csv
from pathlib import Path
rows={455:'''tʂ‘ɑ⁵⁵|tʂ‘ɑ²¹|ʔu⁵⁵tɯ³³; tɕɯ⁵⁵tɯ³³
tʂ‘ɑ⁵⁵|tʂ‘ɑ²¹|ʔu³³tɯ⁵⁵
tʂ‘ɒ⁵⁵|tʂ‘ɒ²¹|ky³³
tʂ‘ɛ²¹|tʂ‘ɛ²¹|gu̠²¹
tʂ‘ə²¹|tʂ‘ə²¹|kɔ³³tɯ³³
ŋɑ¹³|tʂ‘e¹³|(ŋu³³ŋgo⁵⁵) ku¹³
t‘ɯ̠²¹|t‘ɯ̠²¹|ŋɯ³³tɕi³³
t‘e²¹|t‘e²¹|ts‘o⁵⁵
tʂ‘ær²¹|tʂ‘ær²¹|gu⁵⁵
tʂ‘ᴀ²¹|tʂ‘ᴀ²¹|ko⁵⁵tɯ³³
tɕ‘ɛ²¹|tɕ‘ɛ²¹|ko⁵⁵dɛ²¹tu³³
tɕ‘i²¹|ʑᴀ̠⁵⁵|kɣ³³
tɕ‘i⁴⁴|ŋa⁴⁴|tu⁵⁵
tsiu¹³|tsi⁵³|kue⁴⁴e²¹
vie̠²¹|vie̠²¹|ku̠⁵⁵
tʂ‘ɑ²¹|py²¹|ku̠³³
py²¹||ku̠²¹
tɕ‘ɛ²¹|ve̠⁵⁵|mə̠³³tse³³
py²¹|py²¹|k‘o²¹
pa²¹|pa²¹|meŋ³³
tʂʅ⁵³|tʂʅ⁵³|ʔn⁵⁵
ta³³|tʂ‘ʅ³³|ku²¹
tɕ‘i²¹|tɕ‘i³³|k‘u⁵⁵
tᴀ⁵⁵|tᴀ⁵⁵|
ts‘ɛ²¹|ts‘ɛ²¹ 或 vie²¹|tɯ³³
ve̠²¹|ve̠²¹|tu³³
vᴀ̠²¹|vᴀ̠²¹|dɣ³³
tɕ‘ɛ²¹|py²¹|ti²¹''',456:'''li̠⁵⁵ 或 tʂ‘ɑ⁵⁵|ŋɣ²¹|du⁵⁵p‘ɑ²¹; go⁵⁵p‘ɑ²¹|po̠³³le³³
li̠⁵⁵ 或 tʂ‘ɑ⁵⁵|ŋɣ³³|du⁵⁵p‘u̠²¹|gu⁵⁵le³³
tʂ‘ɒ⁵⁵||ky³³|ky³³p‘u̠²¹le³³
tʅ‘o⁵⁵|ŋɯ²¹|go̠²¹|go²¹li³³
ʔɯ³³tʂ‘ə⁵⁵|ʔɯ³³ŋə²¹|go̠¹³|go¹³le²¹
(ŋu³³ŋgo⁵⁵) ŋɑ¹³|||pie³³lie¹³
da̠²¹|tie³³|ɣo⁵⁵|ɣo⁵⁵li³³
lɒ̠²¹|ŋɯ̠²¹|qo̠²¹ (go²¹)|qo²¹ (go²¹)
tʂ‘ær²¹|ŋə̠²¹|tʂo⁴⁴|gu⁵⁵lᴀi³³
tʂ‘ᴀ²¹|ŋɯ³³|tʂu³³gu²¹|gu³³lɛ²²
tɕ‘ɛ²¹|ŋɯ²²|gu̠²¹|gu²¹lɪ̠²²
ʑᴀ̠⁵⁵|ŋɒ⁵⁵|tsɒ⁵⁵|gu⁵⁵lɛ̠²¹
lo⁵⁵|ŋɯ³³|tsu³³|go⁴⁴lɪ²¹
tsiu¹³|ŋoŋ⁵³|pu⁵³|kaŋ²¹lɔ⁴⁴
tʂᴀ⁵⁵|ɬu̠³³|gu̠²¹|gu̠²¹lie²¹
ʔɑ⁵⁵|ku̠⁵³|p‘o³³|ty⁵⁵lɑ⁵⁵
|t‘y⁵³|ty¹³|ty¹³lo³³
ve̠⁵⁵|vu⁵⁵ŋə³³|go̠²¹|go²¹lɑ³³
py²¹|k‘o²¹|lie²¹|lie²¹lɑ⁵⁵
pa²¹|t‘ə²¹|tʂɑ⁵⁵|ta²¹li̠²¹
ly³³|dzʅ⁵³ly⁵³|kɑ³³dɣ²¹|k‘i³³le³³
ta³³|ʔɒ³³n̠ɛ³³|tɕo³³|pɒ³³la³³
tɕ‘i²¹|ɔ³³ŋɛ³³||pu̠³³la³³
xɣ⁵⁵||tɕᴀ⁵⁵k‘u²¹|go²¹le²¹
tie̠³³|t‘y²¹|no⁵⁵pu³³|gu̠²¹lie⁵⁵
|t‘y²¹|gu̠²¹pu³³|gu̠²¹lie³³
|ɬɣ³³|k‘u²¹|gu̠²¹lie²¹
tɕ‘ɛ²¹|ti²¹|ty⁵⁵|ty⁵⁵li⁵⁵'''}
with Path('data/ocr/D430_433_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for n,txt in rows.items():
  for r,line in enumerate(txt.splitlines(),1):w.writerow([n,f'{r:02}']+line.split('|')+([''] if n==455 else []))
