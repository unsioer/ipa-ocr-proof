# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''no²¹ tɤ²¹；no³³ɬi³³|nɛ⁵⁵ pu²¹|nɛ⁵⁵ tʂ‘ǫ³³
no²¹ɬi³³|nɛ⁵⁵ pu²¹|nɛ⁵⁵ tʂ‘ǫ³³
no²¹ pɒ³³ ɬi³³|ŋe̠⁵⁵ pu²¹|ŋe̠⁵⁵ tʂ‘ɒ³³
no³³ ɬi³³|nɪ²¹ p‘i³³|nɪ²¹ ndʑ‘i²¹
no³³ ɬi³³|ŋie̠¹³|ŋie̠¹³ ko³³
lo²¹ po¹³ t‘ɪ³³|hi²¹ du²¹|hi²¹ kɤ³³
na²¹ ʂʅ²¹|ki²¹|ni²¹ p‘i⁵⁵
nɒ⁵⁵ ɬi²¹|ni⁵⁵|ni⁵⁵ p‘o³³
no⁴⁴ po⁴⁴ ɬɪ³³|mɪ⁵⁵ p‘ɪ³³|nɪ⁵⁵ p‘ᴀ⁵⁵
no⁵⁵ t‘i²¹|ni²¹ p‘e̠²¹|ni²¹ tɕi²²
no⁵⁵ ɬi²¹|nɪ²¹ p‘ɪ²¹|nɪ²¹ p‘o²²
nɒ³³ pɒ³³ t‘ɛ¹³|ni¹³ ʈu⁵⁵|ni¹³ xu⁵⁵
nɒ⁵⁵ k‘i⁴⁴|ni⁴⁴ ku³³|ni⁴⁴ ko⁵⁵
lkɑŋ⁵³ k‘ie⁴⁴|mɑ²¹|mɑ²¹ lu²¹
lo⁵⁵ pᴀ⁵⁵ t‘i³³|nɛ²¹ p‘i³³|nɛ²¹ pɛ³³
ʔnɑ²¹ c‘i²¹|k‘a²¹ pi̠²¹|ṃ²¹ lɑ⁵³p‘ɪ̠²¹
nᴀ¹³ ts‘ɪ³³|k‘ᴀ²¹ p‘ɛi⁵³|
no⁵⁵ tɕ‘i²¹|mi²¹ k‘u³³|mi²¹ lɑ̠³³
nu²¹ ts‘ɪ²¹|k‘ᴀ²¹ p‘ie²¹|nu⁵⁵ ts‘ɪ²¹
nu²¹ tɕ‘i²¹|k‘e²¹ p‘e²¹|k‘e²¹ p‘e²¹ dʑi⁵⁵
nɑ²¹ po³³ ts‘ɪ⁵³|mv̩⁵³ nӕ³³|mv̩⁵³ nӕ³³ be³³
na²¹ po³³ tʂ‘ʅ³³|ŋuɛ²¹ liɛ³³|ŋui²¹ dz‘ɪ³³
nḁ²¹ po³³ tɕ‘i³³|k‘a²¹ p‘i⁵⁵|mi²¹ pu²¹
lo⁵⁵pa⁵⁵ɬi³³|nɛ³³p‘i³³|nɛ³³pa³³
lo⁵⁵pᴀ⁵⁵t‘i³³|nie̠²¹p‘i³³|nie̠²¹p‘i³³xɤ̠³³
lo⁵⁵ɬi³³|ne̠²¹|ne̠²¹p‘i²¹
lo⁵⁵pᴀ⁵⁵t‘i³³|ne²¹p‘o²¹|ne²¹bɛr³³
nɑ²¹tɕ‘i²¹|k‘ɑ²¹p‘y²¹|ʔṃ²¹lɑ³³p‘i²¹'''
with Path('data/ocr/C173_176_visual_readings.tsv').open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([199,i]+l.split('|')+[''])
