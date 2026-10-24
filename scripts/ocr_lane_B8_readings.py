# coding: utf-8
import csv
from pathlib import Path
p=Path('data/ocr/C325_328_visual_readings.tsv')
texts={348:'''dᴀ̠²¹bu²¹；do²¹mo³³|to̠²¹dᴀ̠³³bu²¹|bɔ̠²¹s̠u²¹；lɣ³³dɣ³³|mu³³ɣo̠²¹
də³³du³³||lo³³de³³|mu³³ɣo̠²¹
do̠²¹bə²¹|tu̠²¹do̠²¹bə²¹|li³³de³³|mu³³ɣo²¹
du⁵⁵mu³³|tu⁵⁵du⁵⁵ṃ⁵⁵|lu³³di³³|mo³³ɣu²¹
də²¹t‘ə̠²¹|duɪ²¹ɦuɪ²¹|lo³³ndo³³ts̠‘ə³³|
du²¹|t‘o²¹ndzu̠²²|lu³³die³³|mu³³ɣo²¹
mɔ̠³³du̠³³|gɔ³³to⁵¹du̠³³|ʔə³³ṇ⁵⁵ʔa⁵⁵mɔ̠³³du̠³³|
tɔ²¹mɑ³³|pɔ³³pu²¹|lɔ²¹dɣ²¹|mu⁵⁵ɣɔ³³
t‘u̠²¹mær|bæ³³bo̠²¹|du̠ɪ²¹ts̠‘æ⁵⁵|mo³³ᴀ̃³³tsɪ̠²¹
d̠ᴀ̠³³mo²²|tu̠³³to²²|lo²¹tuɪ²²|ɣo²²ko³³
bᴀ³³bu²²|bᴀ³³bu²²tu³³do²²|lᴀ²¹duɪ²²|ɣᴀ²²tsi²¹
di¹³bᴀ⁵⁵|dzu⁵⁵tu¹³|di¹³bᴀ⁵⁵|
ɕi̠³³tɕi̠⁵⁵li̠⁵⁵mɔ³³|dzu³⁵dzu³⁵||
du¹³|t‘oŋ⁴⁴dʑo¹³||
bε̠³³du⁵⁵|tu̠³³du⁵⁵||mo³³ɣo²¹
ʔme⁵⁵tu̠⁵⁵|lɑ²¹du̠²¹|lɑ²¹ti⁵⁵p‘ɑ²¹|nɑ³³
mε⁵⁵tu⁵⁵|dy²¹xu̠³³|lo²¹ko³³p‘ε²¹|
si̠³³lə²¹|dε²¹dʑi²¹|lu²¹dza̠²¹|mu²¹xo³³
sɪ̠³³pu⁵⁵|dɑ²¹dzɪ̠²¹|du⁵⁵ts̠‘uᴀ³³|
sɪ̠³³du̠²¹|to³³du̠⁵⁵||ŋan³³tsi³³
dʑo²¹tsɷ³³||mæ³³dzɷ³³|mv̠³³tɕi³³k‘uɑ²¹
ma³³tɕa³³|tɣ²¹bu²¹|ma³³tɕa³³|mu³³ɣɣ²¹
ma³³tɕε³³t‘o²¹bu²¹|t‘o²¹bu²¹|la²¹pi³³|mu³³ɣa¹³
ba³³bo²¹|mo³³dza²¹|n̠ɣ³³dε³³tɕε²¹|mo³³ɣo²¹
du²¹mu⁵⁵|bε³³bo²¹|lo³³die²¹|mo³³ɣo²¹
ᴀ⁵⁵du²¹mu⁵⁵|bε̠³³bo²¹|tie²¹du⁵⁵|mo³³ɣo²¹
ber³³mu⁵⁵|tu³³to²¹mu⁵⁵|lo³³die²¹|mo³³ɣo²¹
mε⁵⁵tu̠⁵⁵|to³³tu̠⁵⁵|lε²¹i⁵⁵p‘ɑ²¹|ɑ⁵⁵ṃ²¹aŋ³³tsi³³'''}
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for page,text in texts.items():
  for r,line in enumerate(text.splitlines(),1):w.writerow([page,f'{r:02}']+line.split('|'))
