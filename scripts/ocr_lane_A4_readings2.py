# -*- coding: utf-8 -*-
import csv
from pathlib import Path
readings={222:'''ts‘ɯ⁵⁵|tɕi³³|sɔ²¹ p‘u²¹|bɣ³³
ts‘ɯ⁵⁵|tɕi³³|sᴀ²¹ p‘u²¹|ʔᴀ⁵⁵ go̠³³ hɚ¹³
ts‘ɣ⁵⁵|tɕi³³||ᴀ⁵⁵ ŋg‘ᴅ³³tʂ‘ᴅ⁵⁵
ts‘ɪ⁵⁵ pɣ²¹|tɕi³³|sɛ²¹ p‘u²¹|ʔɑ³³k‘ɑ³³zu³³tʂ‘o⁵⁵
ts‘ɯ⁵⁵|tɕi⁵⁵|p‘ə²¹ lə²¹|ts‘ɔ⁵⁵
ts‘y⁵⁵|tɕi¹³|bi⁵⁵ se⁵⁵|
||ʂʅ⁵¹ bo̠²¹|
pi̠³³ fɪ⁵⁵ mɑ³³|tʂi³³|zi²¹ p‘u²¹ si²¹|ᴀ²¹nɣ²¹t‘i³³tu̠²¹
ᴀ̠²¹ts‘ɪ̠²¹ po̠²¹|ᴀ̠²¹tɕɪ⁴⁴|zei³³buɯ⁴⁴luɯ⁴⁴|z̠i³³pᴀo³³
tsi³³pu³³ts‘ɪ²¹|i³³tɕi³³zo²¹|sᴀ²¹p‘u²¹|i³³tɕ‘e̠³³
ts‘u⁵⁵ pu̠ɯ̠²¹|tʂi³³|zi²¹p‘u⁵⁵ɬɛ̠²¹|zo²¹nuɯ³³tɕ‘u²¹
ts‘ɛ̠²¹|tɕe̠³³|lᴀ̠²¹ p‘ɣ⁵⁵|ᴀ³³ ndᴅ³³
tɕ‘e⁴⁴ po⁵⁵|ki³³|z̠i²² p‘ω²¹ lo³³|zᴅ⁴⁴ k‘i²¹
se⁴⁴|ta⁵¹||i̠⁴⁴ tie⁵³
tʂ‘ɪ²¹ mo²¹|tsɪ⁵⁵|sɪ⁵⁵ tʂ‘ᴀ²¹ p‘ə²¹|per⁵⁵ t‘ə³³
ts‘ɪ²¹ fu̠²¹|kuɯ⁵⁵|se²¹ ṃ²¹ pø²¹|z̠i³³
sɛ³³ mo³³ p‘u̠³³|kuɯ³³|sɛ³³ ṃ²¹ p‘u̠³³|z̠i¹³ po³³
bu̠ɯ̠²¹|tɕɪ³³|ku³³|zo²¹ tɕ‘ɪ²¹
bu̠²¹ mu³³|tsɪ⁵⁵ pu³³|su²¹ p‘u̠²¹|ɑ⁵⁵ di³³tɕi³³gɑ⁵⁵
fe⁵⁵|tɕi⁵⁵|sɪ̠²¹ p‘u²¹|z̠i³³ təu³³
sɪ³³ mv̠⁵³|tɕi³³|se¹³p‘v̠³³|tʂ‘ʌ⁵⁵dɣ²¹
ts‘ɪ²¹|tsɪ³³|p‘a³³|a²²z̠i³³ʔi⁵⁵dɣ³³
ts‘ɪ²¹ mo²¹|tɕɪ³³|i⁵⁵ po³³|a³³z̠i³⁵pa⁴⁴t‘ɛ³³
ts‘ɪ²¹pɣ²¹|tɕi⁵⁵|so³³pu³³|pɛ⁵⁵t‘ɣ³³
ts‘ɪ²¹mu²¹pɣ²¹|tɕi⁵⁵|ɕi⁵⁵sᴀ²¹p‘ɣ³³|z̠i⁵⁵pᴀ³³
tʂ‘ʅ²¹mo²¹pɣ²¹|tɕi⁵⁵|ɕi⁵⁵sɛ²¹p‘o³³|pɛ⁵⁵t‘ɣ̠³³
ts‘ɪ²¹mu²¹bɣ²¹|tɕi⁵⁵|ɕi⁵⁵ser²¹p‘o²¹|t‘ɛr³³
ts‘ɪ²¹fu²¹|kuɯ⁵⁵|ɕɛ²¹ṇ²¹pi²¹|''',223:'''tɕǫ⁵⁵z̠i²¹|ʂʅ⁵⁵|no̠⁵⁵ bi³³; no⁵⁵be³³
tɕǫ⁵⁵ zi²¹|ʂʅ⁵⁵|no³³ nv⁵⁵
tʂᴅ⁵⁵|ɕi⁵⁵|no⁵⁵ be³³
tɕɛ⁵⁵|ɕi⁵⁵|no³³ bɪ³³
tʂɚ⁵⁵ z̠i²¹|ɕi⁵⁵|nɔ⁵⁵ bie³³
tɕe⁵⁵|ʂi⁵⁵|no²¹bɪ²¹
kɚ²¹|mi̠²¹|ni⁵⁵ bi⁵¹
tɕɛ⁵⁵|mɪ²¹|nᴅ³³ pɪ³³
tɕæ⁵⁵|sæ³³|nu⁴⁴ z̠ɪ⁴⁴
tʂᴀ⁵⁵|mi²¹|no³³ bo̠²¹
kɛ⁵⁵|mɪ²¹ kɛ⁵⁵|no³³ zi̠²²
tɕi̠³³ z̠e̠²¹|ɕe̠⁵⁵|nu⁵⁵ ku⁵⁵ mi̠⁵⁵
ʔo̠⁵⁵ z̠i²¹|ŋo⁵⁵|no⁵⁵
a⁴⁴|a⁴⁴ zɔ⁴⁴|tsoŋ⁵³ noŋ⁵³
tʂɛ̠²¹ z̠i²¹|ʂɛ³³|no⁵⁵ t‘i³³
ce²¹|mi²¹ k‘ɑ²¹|ʔnø²¹
kɛ²¹||ny⁵⁵ ɣɯ¹³
kɛ⁵⁵ z̠i³³|mɪ²¹|nə̠⁵⁵
kuɑ²¹|kuɑ²¹ mi²¹|ny⁵⁵ nœ²¹
kuɑ²¹||nə²¹
tɕʌ⁵⁵ z̠i²¹||nɑ²¹ tsω³³ni³³
ku̠²¹|zʅ²¹|na²¹ bi⁵⁵
ku²¹|zʅ²¹|n̥a²¹ bi⁵⁵
tɕᴀ⁵⁵zi²¹|sa̠³³|no⁵⁵tʂ‘ʅ²¹
dzᴀ̠²¹z̠i²¹|sᴀ³³|no⁵⁵ts‘ɪ²¹
tsɛ̠²¹z̠i²¹|su³³|no⁵⁵tʂ‘ʅ²¹
dzɛ̠r²¹z̠i²¹|ser³³|no⁵⁵ts‘ɪ²¹
dʑɛ²¹ɣɯ⁵⁵|mi²¹k‘ɑ²¹|n̠ɣ²¹'''}
with Path('data/ocr/C197_200_visual_readings.tsv').open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for page,s in readings.items():
  for i,l in enumerate(s.splitlines(),1):w.writerow([page,i]+(l.split('|')+['']*4)[:4])
