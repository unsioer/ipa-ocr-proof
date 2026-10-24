# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''nᴀ²¹tʂʅ⁵⁵|no³³ mo³³；no²¹bi̠²¹|no³³ mo³³ ɬu²¹
nᴀ²¹tʂʅ⁵⁵|no³³ ku²¹|no³³ ɬu³³
nᴀ²¹tɕɣ⁵⁵|no³³ mo³³|no³³ mo³³ ɬu³³
nɑ̠³³ ɬi³³|no³³ bɪ²¹|
na³³ ɬi³³|nɔ⁵⁵ bə̠¹³|nɔ⁵⁵ ɬɔ⁵⁵
nɑ³³ tʃi⁵⁵|no²¹ bɪ²¹|no²¹ bɪ²¹ du¹³
ne⁵¹ ʂʅ²¹|nɒ̠³³ bɯ³³|nɒ̠³³bɯ³³ ne⁵¹ du̠³³
ne̠³³ ɬi²¹|nɒ³³ pɪ³³ ne̠³³|nɒ³³ dɤ²¹ pu⁵⁵
nᴀ³³ ɬɪ³³|nu⁴⁴ bei̠²¹|nu⁴⁴ bei̠²¹ ɬo̠²¹³
ve̠³³ t‘i²¹|no³³ bo̠²¹|no³³ bo̠²¹ ne̠³³ bᴀ⁵⁵
nɪ³³ ɬi²¹|nu̠³³ bu̠²¹|nu̠³³ bu̠²¹ po⁵⁵
mu⁵⁵ t‘ɛ¹³|nu⁵⁵ ku⁵⁵|nu⁵⁵ ku⁵⁵ dɤ¹³
na²¹ k‘i⁴⁴|nɒ³³ mɒ³³|nɒ³³ duɯ⁴⁴
k‘i¹³ ʑɑ⁵³|tʂoŋ⁵³|tʂoŋ⁵³ tʂu̠²¹
ne̠³³ t‘i³³|no⁵⁵ ko̠²¹|no⁵⁵ ko̠²¹ du³³
ʔmɪ̠³³ c‘i²¹|ʔnɑ⁵⁵ k‘u̠³³|ʔnɑ⁵⁵ k‘u̠³³ k‘u⁵⁵ du̠⁵⁵
me⁵⁵ ts‘ɪ⁵³|nu̠⁵⁵ k‘u̠³³|nu̠⁵⁵ k‘u̠³³ mei⁵⁵
me̠³³ tɕ‘i²¹|no̠³³ bi³³|no̠³³ k‘u³³
miᴀ³³ ts‘ɪ²¹|nu̠⁵⁵ tʂ‘u̠⁵⁵|
mia³³ tɕ‘i²¹|nu⁵⁵ k‘u⁵⁵|mu⁵⁵ k‘u⁵⁵ k‘a³³ k‘ɯ²¹
me³³ ts‘ɪ³³|nɑ⁵³ tsv̩⁵³|nɑ³³ tsv̩⁵³ kv̩³³
nɛ³³ tʂ‘ʅ³³|na²¹ bi⁵⁵|na²¹ bi⁵⁵ du⁴⁴ du³³
nɔ̰³³ tɕ‘i³³|nḁ²¹ bi⁵⁵|nḁ³³ dzu̠³³
ne̠³³ɬi³³|no⁵⁵bu²¹|no⁵⁵du³³
nie̠³³t‘i³³|no⁵⁵bɤ̠²¹|no⁵⁵go²¹du³³
ne³³ɬi³³|no⁵⁵ko̠²¹|no⁵⁵tɤ²¹
nᴀ³³t‘i³³|no⁵⁵ko̠²¹|no⁵⁵tu³³
mi̠³³tɕ‘i²¹|nɑ⁵⁵k‘u̠³³|nɑ⁵⁵k‘u̠³³k‘u̠³³du̠⁵⁵'''
with Path('data/ocr/C173_176_visual_readings.tsv').open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([197,i]+l.split('|')+[''])
