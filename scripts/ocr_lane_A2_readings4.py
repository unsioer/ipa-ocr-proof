# -*- coding: utf-8 -*-
from pathlib import Path
rows={154:'''mo³³ du̠ɯ⁵⁵|mo³³ ts̠i⁵⁵|mo³³ mi̠⁵⁵|ɬo̠⁵⁵ ŋo³³
mo³³ du̠ɯ⁵⁵|mo³³ ts̠i³³|mo³³ ni⁵⁵|dzo²¹ zo³³ ɬo̠⁵⁵go³³
mo³³ du̠ɯ⁵⁵|mo⁵⁵ ts̠i⁵⁵|mo³³ mi̠⁵⁵|ɬu̠⁵⁵ ŋɒ³³
|ṃ³³ tsɪ³³|ṃ³³ ndzo̠³³|dzu²¹ mi²¹
ɣu⁵⁵ ko̠²¹|ɣu⁵⁵ ts̠i³⁵|ɣu⁵⁵ mb‘ɯ³³|gə³³ ŋə⁵⁵
mo²¹ t‘u³³|mo³³ du³³tsɪ³⁵|mo³³ mɪ³⁵|go³³ ɬie³⁵
lɒ³³z̠i³³s̠ɑ²¹|mɒ³³ ts̠ɪ⁵⁵|mɒ³³ nio⁵¹|no⁵⁵ ɣa⁵⁵
mɑ³³ o²¹pi⁵⁵|mɑ³³ tsi⁵⁵|mɑ³³ tɬu³³|ɬo⁵⁵ ŋɛ²¹
muɯ⁴⁴ kə³³|muɯ⁴⁴ tsei⁵⁵|muɯ⁴⁴ duɯ³³ zɪ³³|ɬo⁵⁵ hõ̠²¹³
mo³³ ku̠ɯ⁵⁵|mo³³ ts̠i⁵⁵|mo³³ duɯ³³|lu̠⁵⁵ ŋo²¹
mo³³ kuɯ³³|mo³³ tsi³³|mo³³ nu̠ɯ²¹|ko³³ mo³³
mo³³ ko̠³³pᴀ¹³|mo³³ tsɛ¹³|mo³³ mɛ̠⁵⁵|tçu̠³³ mu³³
ʔa⁵⁵ ke⁵⁵|mɒ³³ tçi̠⁴⁴|mɒ³³ mi⁵⁵|tsɒ³³ mɒ³³
mə¹³ koŋ⁵³|mə¹³ boŋ⁴⁴|mi²¹|zə¹³
ɣo²¹ to³³|ɣo²¹ tsɪ²¹|ɣo²¹ ṇi²¹|ts̠o⁵⁵ mo⁵⁵
va²¹ di̠²¹|mɑ⁵⁵ tsɪ²¹|va²¹ ṃ²¹|hɑ⁵⁵
|mo³³ tsɪ⁵⁵|mo³³ dz̠ɛ³⁴|xo¹³
mo³³ du̠ɯ²¹|mo³³ ts̠i⁵⁵|mɑ³³ mu̠ɯ²¹|lo̠⁵⁵ mo̠²¹
|mu⁵⁵ ts‘ɪ̠²¹|mu⁵⁵ zu²¹|
mu⁵⁵ kuɯ²¹|mu⁵⁵ tsɪ²¹|ts̠u̠¹³ sun²¹|ts̠uan³³ tçɑ³³
mɑ²¹ ko̠³³|mɑ²¹ tsɪ⁵³|mɑ²¹ tsɑ³³|bæ³³
ma⁴⁴ bɒ³³kɒ³³|ma³³ tsɪ⁵⁵|ma²¹ mu⁵⁵|dza³³ zɪ³⁵
ma³³ bu̠³³ ku̠³³|ma³³ tsɪ⁵⁵|ma²¹ mu⁵⁵|dza³³ bo³⁵
mo⁵⁵kɣ̠³³|mo⁵⁵ts̠i²¹|mo⁵⁵mi̠²¹|
mo⁵⁵kɣ³³|mo⁵⁵tçi̠²¹|mo⁵⁵dzu²¹|tso⁵⁵mu⁵⁵
ɣo²¹ku³³|ɣo²¹tçi̠²¹|ɣo²¹bu³³|tso⁵⁵mo⁵⁵
ɣo²¹ku³³|mo⁵⁵tçi̠²¹|ɣo⁵⁵tɣ³³|tso⁵⁵mo⁵⁵
va²¹di̠²¹|taɪ²¹|vɑ²¹ṃ²¹|hɑ⁵⁵''',155:'''dzo²¹s̠ʅ⁵⁵ mo²¹|ts̠‘e²¹|ts̠‘e²¹ ɬi⁵⁵
s̠ʅ⁵⁵ mo²¹|ts̠‘ɣ²¹|ts̠‘ɣ²¹ ɬi⁵⁵
çɣ⁵⁵ mo²¹|tçe̠²¹|tç‘e̠²¹ ɬi⁵⁵
s̠ɪ⁵⁵ mu²¹|tç‘ɪ²¹|tç‘ɪ²¹ ɬi⁵⁵
dzu²¹ s̠ɯ⁵⁵|tç‘e²¹ sə³³|tç‘e²¹ ɬi⁵⁵
dzo²¹ s̠y⁵⁵|ts̠‘i²¹ se³³|ts̠‘i¹³ ho⁵⁵
no⁵⁵ ɣa⁵⁵ s̠ʅ²¹|tçi̠³³|zʅ²¹
s̠i⁵⁵ mɑ³³|tç‘ɪ³³ mɑ³³|tç‘ɪ³³ ɬɪ⁵⁵
szu̠²¹³ s̠ʅ²¹|tç‘ær²¹³ sær³³|tç‘ær²¹³ ɬɪ̠²¹
s̠i⁵⁵ ts̠‘o²²|tç‘ɪ²² sᴀ²¹|li⁵⁵
dzo²² s̠u⁵⁵|dzo²² tçɪ̠⁵⁵|tç‘ɪ²² li⁵⁵
tçu̠³³ sɣ̠³³|ts‘e̠³³|ts‘e̠³³ sɣ̠³³
tsɒ³³ su⁵⁵|tɪ³³ ɣɒ³³ tç‘i²¹|tç‘i²¹ li⁵⁵
diu⁵³ tçə²¹|k‘ɔ¹³|k‘ɔ¹³ tço⁴⁴
tç‘e²¹ s̠ʅ²¹|tç‘e²¹ s̠er³³|tç‘e²¹ s̠ʅ²¹
hɑ⁵⁵ s̠ɪ²¹|tç‘i⁵⁵|
xo¹³ s̠ɪ³³|tç‘i¹³(sɛ³³)|tç‘i¹³ zʅ³¹
lo̠⁵⁵ mo̠²¹ s̠ɪ⁵⁵|tç‘ɪ³¹ sɛ²¹|li⁵⁵
ts̠‘u⁵⁵ s̠ɪ²¹|tç‘u⁵⁵ suɑ²¹|ts̠‘u⁵⁵ ʔl²¹
ts̠‘ɪ³¹ s̠u̠²¹|ts̠ɯ⁵⁵ s̠ɑ²¹|ts̠‘ɯ⁵⁵ li²¹
s̠ɷ⁵⁵ ts̠‘ʌ⁵³|ts̠‘ɪ⁵⁵ sæ⁵³|lɣ⁵⁵ zɑ³³
dza³³ s̠ɪ⁴⁴|ts̠‘ɣ³³|ts̠‘ɣ³³ ɬo⁴⁴
dza³³ lɪ³⁵|ts̠ɣ³³|ts̠‘ɣ³³ ɬo³⁵
ᴀ²¹s̠ʅ²¹|tç‘e²¹sɛ³³|ts̠‘ʅ²¹s̠ʅ²¹
sɪ²¹k‘o²¹|tç‘e²¹sɛ³³|tç‘e²¹sɪ²¹
s̠ʅ²¹mo²¹|tç‘e²¹sɛ³³|tç‘e²¹s̠ʅ²¹
sɪ²¹mo²¹|tç‘e²¹|tç‘e²¹sɪ²¹
hɑ⁵⁵s̠ʅ²¹|tç‘i⁵⁵|tç‘i⁵⁵ḷ²¹'''}
with Path('data/ocr/C129_132_visual_readings.tsv').open('a',encoding='utf-8') as f:
 for page,txt in rows.items():
  lines=txt.splitlines();assert len(lines)==28,(page,len(lines))
  for i,line in enumerate(lines,1):f.write(str(page)+'\t'+str(i)+'\t'+line.replace('|','\t')+ ('\t' if page==155 else '')+'\n')
