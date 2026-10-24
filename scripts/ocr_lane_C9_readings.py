# -*- coding: utf-8 -*-
import csv
from pathlib import Path
rows={324:'''xo³³ɬɯ³³|ts‘e³³ du³³；ts‘e³³ʑi³³|ɣɔ⁵⁵ ʑi³³|ndʑʅ²¹；ndʑ‘i²¹
xo³³ɬɯ³³|ts‘i³³ ʑi³³|vᴀ̠⁵⁵ ʑi²¹|dʑʅ²¹
vᴀ̠⁵⁵xo³³ ɬɣ³³|ts‘e³³ du³³|ɣɒ⁵⁵ ʑi³³|n̩dʑ‘i²¹
|ɣo⁵⁵ ts̠ɑ³³|ɣo⁵⁵ ts̠ɑ³³ ʑi²¹|ndʑ‘i²¹
xu³³ mɔ⁵⁵|ts‘ɔ³³ ʑi⁵⁵|ɣo⁵⁵ ʑi²¹|ndʑ‘i²¹
xu³³ ba³³ me⁵⁵|ts‘ɣ³³ du³³|ɣo⁵⁵ ʑi³³|ndʑi̠²¹
xɑ̠²¹ ts̠ʅ²¹|ʔo²¹|ʔo²¹ ʑʅ³³|dʑʅ³³
ve²¹xɒ²¹mo²¹mɑ³³|ɣo²¹|ɣo²¹ ʑi²¹ sɒ²¹|ts̠i²¹
vᴀ⁵⁵ xu³³ mo⁴⁴|o̠²¹ ts̠ᴀ³³|o̠²¹ ts̠ᴀ³³ ʑi̠²¹³|dʑi̠²¹³
ve̠²¹ xo²¹ i³³ lɯ³³|tso³³ ts‘i²¹ ʑi²²|vu²¹ tɕe̠⁵⁵ts‘o²¹ʑi²²|tɕi²²
lᴀ̠²¹ ʑu̠²¹|vʉ²¹ tɕi̠⁵⁵|vʉ²¹ tɕi̠⁵⁵ ʑi̠²²|dʑi²²
xo³³ nu³³|ɣɒ¹³ dzo³³ ts‘ɒ¹³|ɣɒ¹³ ʑe̠²¹|dʑe̠³³
|dzɒ²¹ sɪ⁵⁵|dzɒ²¹ sɪ⁵⁵ ʑi²¹|ʔɒ⁵⁵ dʑi²¹
|ɣɑŋ²¹|ɣɑŋ²¹ ʑe¹³|dʑe¹³
lᴀ̠²¹ ʑu̠²¹|ɣᴀ²¹|ɣᴀ²¹ tsɪ̠²¹ ʑi²¹|dʑʅ²¹
xɑ²¹ ʔị⁵⁵|wu²¹ tɕi̠²¹|ɣɯ⁵⁵ ba³³|dʑʅ²¹
xo²¹ xɛ⁵⁵|ɣᴀ²¹|ɣᴀ²¹ tbi⁵⁵ ɣɯ¹³|dʑʅ¹³
xo²¹ lɯ³³|vɑ²¹ tɕe̠⁵⁵|vɑ²¹ tɕe̠⁵⁵ vɑ²¹ ʑi³³|dʑɛ³³ p‘ɛ²¹
|ʑɑ²¹|ʑɑ²¹ zɪ⁵⁵|dʑɪ̠⁵⁵ p‘ɑ²¹
|ʑɑ²¹|ʑɑ²¹ ʑi⁵⁵|dʑu̠⁵⁵ p‘ɑ²¹
xɑ³³ lɣ⁵³|dzɑ²¹ dzᴀ³³ dʑi²¹|ɣo²¹ ʑi²¹|dʑʅ²¹
xɣ³³ li³³|ts‘i⁴⁴ du³³|ts‘i⁴⁴ du³³ zɪ³³|dʑʅ²¹
la³³ ʑu̠³³|ts‘i³³ du³³|ʑɪ³³|dʑʅ³³
|ɣᴀ²¹tse²¹|ɣᴀ²¹tse²¹ʑi⁵⁵|dzi²¹
vie²¹xo³³ɬu⁵⁵|ɣᴀ²¹|ᴀ²¹tɕi²¹ʑi²¹|dʑi²¹
|dʑʅ²¹dᴀ²¹ɣᴀ²¹|ɣᴀ²¹ʑi⁵⁵|dʑʅ²¹
lᴀ̠²¹zu²¹|ɣɒ²¹|tsᴀ̠²¹ʑi²¹|dʑɪ̠²¹
xɑ²¹ḷ⁵⁵|ɣu²¹|ɣɯ⁵⁵ba³³|dʑʅ⁵⁵'''}
def save(batch):
 with Path(f'data/ocr/{batch}_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for p,s in rows.items():
   lines=s.splitlines();assert len(lines)==28
   for i,line in enumerate(lines,1):
    v=line.split('|');w.writerow([p,f'{i:02}',*v,*(['']*(4-len(v)))])
if __name__=='__main__':save('C301_304')
