# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''lᴀ̠⁵⁵ ko̠²¹ ts‘ɯ̠²¹|lᴀ̠⁵⁵ puɯ²¹；lᴀ̠⁵⁵duɯ³³|lᴀ̠⁵⁵ pu³³
lᴀ̠⁵⁵ku̠²¹ ts‘ɯ̠²¹||
lᴀ̠⁵⁵ guɯ²¹ ts‘ɤ²¹|lᴀ̠⁵⁵ ts‘i²¹|
lɑ̠²¹ bu³³|lɑ̠²¹ duɯ³³|lɑ̠²¹ ɣɯ³³ po̠³⁵
la̠¹³ puɯ³³|la̠¹³ nd‘i²¹|la¹³ pɔ⁵⁵
ko²¹ po²¹|lɑ¹³ dy³³|
le⁵⁵ gu̠³³ tʂ‘ʅ²¹|le⁵⁵ k‘u³³ ɕɒ̠³³|le⁵⁵ pa⁵⁵ s̠o̠²¹
le̠²¹ q‘u²¹ ts‘i³³|le̠²¹du⁵⁵ mɑ³³|le̠²¹ ɣɯ²¹
lᴀ⁵⁵ puɯ³³|lᴀ⁵⁵ buɯ⁴⁴ buɯ⁴⁴|
le̠²¹ pu⁵⁵ ts‘i²¹|le̠²¹ duɯ⁵⁵|ve̠²¹ p‘ᴀ²²
lɪ̠²¹ pu⁵⁵|lɪ̠²¹ do⁵⁵|lɪ̠²¹
lo⁵⁵ ts‘ɤ⁵⁵|lo⁵⁵ t‘u̠²¹|lo⁵⁵ bu̠²¹
la⁴⁴ puɯ³³ mɒ³³|la⁴⁴ du⁴⁴|la⁴⁴ p‘a²¹ mɒ³³
lɔ⁴⁴ du⁴⁴|lɔ⁴⁴ do⁴⁴|lɔ⁴⁴ poŋ⁴⁴
lie̠²¹ pu³³|lie̠²¹ du³³|lie̠²¹ ɣɯ³³ po²¹
lɪ̠³³ku̠²¹ts‘ɪ⁵⁵ṇ⁵⁵|lɪ̠²¹ du̠²¹|lɪ²¹wɑ²¹vʌ²¹zɑ²¹du̠⁵⁵ŋɯ³³
lei⁵⁵ k‘o³³||
le̠²¹ ku³³ zo²¹|le̠²¹ du²¹|le̠²¹ pɑ³³
|lᴀ̠²¹ du̠²¹|uɑ⁵⁵ p‘y²¹
la²¹tin⁵⁵tsɪ³³|la²¹ du̠²¹|la²¹ p‘ɑ⁵⁵
le³³ nɤ²¹|le³³ dɤ³³|le⁵⁵ p‘æ³³
ku²¹ ts‘i²¹|li⁵⁵ tɕo³³|li⁵⁵ da³³
ku²¹ tsɪ²¹|lo⁵⁵ dl³³|lo⁵⁵ da³³
le̠²¹pu²¹|le̠²¹bɛ²¹|le̠²¹ɣu̠³³
lie̠²¹ŋu²¹ts‘ʅ²¹|lie̠²¹bɛ²¹|lie̠²¹po³³
lie̠²¹pu²¹|lie̠²¹bɛ²¹|lie̠²¹ɣu̠³³
lᴀ̠²¹pu³³|lᴀ̠²¹pu³³|lᴀ̠²¹ɣɤ³³bo̠²¹
|li̠²¹du̠²¹|'''
with Path('data/ocr/C181_184_visual_readings.tsv').open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([207,i]+l.split('|')+[''])
