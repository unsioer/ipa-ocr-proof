# -*- coding: utf-8 -*-
import csv
from pathlib import Path
p=196
s='''nᴀ²¹sǫ³³|nᴀ²¹kɔ³³|nᴀ²¹t‘u³³|nᴀ²¹ndʑ‘u³³
nᴀ²¹mo³³|nᴀ²¹mo³³ kɔ³³ lɔ³³|nᴀ²¹t‘u³³|nᴀ²¹duɯ³³
nᴀ²¹sɒ³³|||nᴀ²¹nd‘ɤ³³
|nɑ̠³³ zu³³|nɑ̠³³ tʂ‘ɯ³³|nɑ̠³³ ndʐ‘ʅ³³
na³³ sə³³|na³³ na³³|na³³ t‘ɯ⁵⁵|na³³ ʑi⁵⁵
nɑ³³ mo³³|nɑ³³ nɑ³³|nɑ³³ t‘ɯ¹³|nɑ³³ ndʑi³³
ne⁵¹ ku̠³³ lu̠³³|ne⁵¹|ne⁵¹ s̠u̠³³|ne⁵¹ dzʅ³³
ne̠³³ si²¹ ni³³ mɑ³³|ne̠³³ si²¹ ni³³ zɒ²¹|ne̠³³ ɬu²¹|ne̠³³ ʐi²¹
nᴀ³³ mӕr³³|nᴀ³³ sӕr³³|nᴀ³³ t‘ɯ⁴⁴|nᴀ³³ ʑɪ⁴⁴
ne̠³³ mo²² zo²¹|ne̠³³ mo²² ᴀ⁵⁵ne̠³³ mo³³|ne̠³³ t‘o²²|ne̠³³ ʐi²²
nɪ³³ lɛ²² mo²²|nɪ³³ lɛ²² mo²²nɪ²²pu̠³³|nɪ³³ lɛ²² mo²²ɬo²²buɯ²¹|nɪ³³ ʐi²²
mu⁵⁵ ɕi³³|mu⁵⁵ no⁵⁵|mu⁵⁵ p‘i̠³³|mu⁵⁵ ʑe²¹
na²¹ kɯ³³ mɒ³³|na²¹ mɒ³³|na²¹ k‘u²¹ mɒ³³|na²¹ ʑi²¹
k‘i¹³ mɔ¹³|k‘i¹³ nɔ⁴⁴|k‘i¹³ p‘iu¹³|k‘i¹³ ʑe¹³
ne̠³³ du³³ ʂer³³|||ne̠³³ ʐi³³
ʔmɪ̠³³ ɑ⁵⁵ ɣɯ³³|ʔmɪ̠³³ nɪ̠³³|ʔmɪ̠³³ fu̠⁵⁵|ʔmɪ̠³³ ɣɯ⁵⁵
mei⁵⁵ sɛ²¹|mei⁵⁵ nei⁵⁵|mei⁵⁵ p‘u̠¹³|mei⁵⁵ dzɪ³³
me̠³³ sɛ²¹|me³³ sɛ²¹ kɑ³³|me³³ p‘u̠³³|me³³ bi̠³³
miᴀ³³ kɑ⁵⁵|miᴀ³³ kɑ⁵⁵ nᴀ³³|miᴀ³³kɑ⁵⁵ p‘u̠⁵⁵|miᴀ³³ bɪ⁵⁵
mia³³ ʂɑ²¹|mia³³ nɑ³³ zu²¹|mia³³ p‘u⁵⁵ zu²¹|mia³³ bi⁵⁵
kɔ̠³³ ʂӕ³³|kɔ̠³³ne³³|kɔ̠³³ts‘ɤ³³|me³³ dzɪ⁵⁵
nɛ³³ ma³³|nɛ³³ niɛ³³|nɛ³³ t‘u³³|nɛ³³ dz‘ɪ³³
nɔ̰³³ ma³³|nɔ̰³³ nɔ³³|nɔ̰³³ tɕ‘u³³|nɔ̰³³ bɪ³³
ne̠³³sɛ³³||ne̠³³ɬu²¹|ne̠³³ʑi³³
nie̠³³sɛ³³dzʑi⁵⁵|nie̠³³kᴀ⁵⁵nie̠³³|nie̠³³kᴀ⁵⁵t‘u⁵⁵|nie̠³³ʑi²¹
ne³³ɕɛ³³|ne³³kᴀ⁵⁵ne³³|ne³³kᴀ⁵⁵t‘u²¹|ne³³ʑi⁵⁵
nᴀ³³sɛr³³|nᴀ³³sɛr³³|nᴀ³³t‘u⁵⁵|nᴀ³³ʑi³³
|||mi̠³³dzɪ⁵⁵ɣɯ⁵⁵'''
f=Path('data/ocr/C173_176_visual_readings.tsv')
with f.open('w',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for i,l in enumerate(s.splitlines(),1):w.writerow([p,i]+l.split('|'))
