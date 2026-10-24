# coding: utf-8
import csv
from pathlib import Path
rows={713:'''dᴀ̠²¹|tɕɔ³³|mb‘ɣ⁵⁵; lɣ²¹
mᴀ²¹tsu⁵⁵|tɕɔ³³|bɣ⁵⁵
be³³|tʂɒ³³|tɒ³³go³³
|tɕo³³|lu̠²¹lu̠²¹
bie³³|pa⁵⁵|tɔ⁵⁵ko⁵⁵
|tɕo¹³|p‘i²¹
tu̠¹³|nuɪ²¹|p‘i³³
ts‘ɣ²¹|tʂi²¹|lɣ³³
xuᴀi̠²¹³|lo̠²¹³|pi̠²¹
de̠³³|tɕi²¹|pi²²
gᴀ̠²²|tɕɪ²¹|luɪ²¹ 或 p‘i²¹
xue¹³|tɕæ³³|p‘i̠²¹
ts‘a⁴⁴|mɔ⁵⁵|p‘ɪ²¹
|nio¹³|muŋ⁴⁴
mᴀ²¹no⁵⁵|tʂ‘uᴀ⁵⁵|p‘i²¹
p‘ɪ³³ɣ̣²¹|mɪ̠³³|p‘i³³
mᴀ²¹dᴀ³³|ny⁵⁵|p‘i²¹
ts‘ɑ³³lɑ̠⁵⁵be̠³³|xɛ³³|tɑ³³go³³
|mio³³|di²¹
bia³³|miau³³|p‘i¹³
t‘ɪ⁵³|qɣ³³|ɑ³³zɑ³³
ha⁵⁵a²¹dʑo³³ts‘o³³|li⁵⁵dz‘ɣ³³|li⁵⁵lɪ³³
a²¹bo²¹|dʑi³³|lɪ̠³³
ma²¹no⁵⁵|k‘uᴀ⁵⁵|kɛ²¹
mᴀ²¹ts‘ɣ²¹xᴀ̠²¹|ts‘ᴀ⁵⁵|lɣ³³
mᴀ²¹no⁵⁵|tʂ‘uᴀ̃⁵⁵|p‘i²¹
mᴀ²¹no⁵⁵ts‘ᴀ²¹|ts‘uᴀ⁵⁵|lɣ³³ 或 p‘i²¹
p‘i³³|ts‘uɑŋ⁵⁵|p‘i²¹''',714:'''fɔ̠²¹|fɔ̠²¹|dzɪ³³|dzɪ³³
fɔ²¹|fɔ²¹|dzə¹³|dzə³³
fɒ²¹|fɒ̠²¹|dzɪ³³|nɛ⁵⁵
fɛ̠²¹|fɛ̠²¹|ʑi²¹ʂɩ³³|nuɪ³³
fə̠²¹|fə̠²¹|ʔe³³|ʔe³³
fe²¹|fe²¹|ʑi²¹tɑ³³|
fə³³|fə³³|ni⁵¹|ni⁵¹
fɛ̠²²|fɛ̠²²|nɣ̣³³|nɣ̠²²
fæ̠⁵⁵|fæ̠⁵⁵|æ³³|nə̠²¹tʂ‘ɩ²¹tʂ‘ɩ²¹
fᴀ³³|fᴀ³³|nᴀ̠³³tʂi³³|nuɪ̠³³dzɛ²¹
fɛ²²|fɛ²²|nᴀ̠³³|nuɪ²²
vi̠³³|vi̠³³|ts‘ɛ¹³|ts‘æ̠²¹
ts‘o²¹|ts‘o²¹|dʑɪ⁴⁴|nu³³dza³³
pi¹³|pi¹³|bie⁴⁴|
fɛ̠²¹|fɛ̠²¹|nɛ̠³³|nɔ²¹
fe³³|fe³³|ɣu⁵⁵tʂ‘ɑ²¹|tʂ‘ɑu²¹
xɛ⁵⁵|xɛ⁵⁵|tʂ‘ɩ²¹|tʂ‘ɩ²¹
xɛ³³|xɛ³³|tʂ‘ɩ²¹|mi³³dzi²¹ni³³
xuɑ³³|xuɑ³³|dzɪ²¹|dzɪ²¹zi⁵⁵
xuɑ³³|xuɑ³³|dzɪ²¹|dzɪ²¹
hæ²²|sɪ⁵³hæ³³|dzɣ⁵³|
vu³³|vu³³|a⁴⁴dzi³³|a³³dzi³³
vu³³|vu³³|a³⁵dzi³³|a³⁵dzi³³
fa̠²¹|fa̠²¹||xɛ̠²¹nɣ²¹
fa̠²¹|fa̠²¹||nɣ²¹
fɛ̠²¹|fɛ̠²¹||lᴀ⁵⁵
fɛ̠r̠²¹|fɛ̠r̠²¹||nɣ²¹
fɛ³³|fɛ³³||tʂ‘ɑu²¹ 或 zin³³''',715:'''çi⁵⁵|ɬuɪ³³|dzɪ³³
çi⁵⁵|mɔ⁵⁵|dzə³³
xi̠⁵⁵|ɬɣ³|dzɪ³³
bi̠²¹|ɬ³³|dzɛ³³
xi̠¹³|ɬuɪ³³|dzə³³
xɪ¹³|ɬɣ¹³|dze³³
ʂɩ⁵⁵|mo²¹|dʑi²¹
çi̠²¹|ɬu³³|dzi²¹
çɪ⁵⁵|ɬu⁴⁴|ᴀ̠²¹dzæ³³
ɪ³³çi̠²¹|i³³luɪ³³|i³³dzɛ²¹
çi̠²¹|lu³³|dzɛ²¹
çe¹³|lɛ̠³³|xo³³dzɒ¹³
çi̠⁵⁵|muɪ⁴⁴|ʔɒ³³dʑɪ⁴⁴mɒ³³
xi⁵³|li¹³|zɛ²¹
sɪ̠²¹|ɬu⁵⁵|dʑɛ̠r³³
xɣ̣²¹|zɩ⁵⁵|dzɪ²¹
xuɪ⁵⁵|zɩ⁵⁵|dzɪ²¹
çi²¹|luɪ̠³³|dzi²¹
sɪ̠²¹|dzɪ⁵⁵|dzɪ²¹
tʂ‘ɩ³³çi̠²¹|tʂ‘ɩ³³p‘e⁵⁵|tʂ‘ɩ³³dzɪ²¹
çi³³çi²¹|lɣ⁵⁵lɣ⁵⁵|xɑ⁵³dzɣ⁵³
a³³sɪ̠⁵⁵|a⁴⁴li³³|a⁴⁴dzi³³
a³³ʂɪ̠⁵⁵|a³⁵li³³|a³⁵dzi³³
çi̠²¹|ɬuɪ⁵⁵|dzɛ³³
çi̠²¹|ɬuɪ⁵⁵|dzɛ³³
çi̠²¹|ɬɣ⁵⁵|dzɛ³³
çi̠²¹|ɬɣ⁵⁵|tsɛr³³
xu̠²¹|ts‘ɪ²¹kṳ²¹|dzi²¹''',716:'''mə²¹|t‘ᴀ̠²¹|dɣ³³|çe³³; ʂọ³³
mə²¹|t‘ᴀ²¹|li̠⁵⁵|çe³³
mə²¹|t‘ᴀ²¹|mᴀ²¹t‘ᴀ²¹|xɛ̠³³
mɛ̠²¹|pɪ²¹|nɪ̠²¹tɩ‘ɩ²¹|çɪ³³
mə²¹|pe̠²¹|ma²¹pe̠²¹|ʂə⁵⁵
me²¹|t‘ɑ³³|mɑ²¹t‘ɑ³³|to²¹ʂe¹³
mi³³|t‘e⁵¹|di²¹|ne⁵⁵
mɛ³³|t‘e³³|ni⁵⁵du̠²¹|ne³³
ᴀ̠²¹mæ⁵⁵|pei⁵⁵|mᴀ̠̃²¹pei⁵⁵|nᴀ⁵⁵
i³³mɛ³³|t‘e̠³³ 或 pi̠²²|di⁵⁵ 或 ɒ̠⁵⁵do²¹|ne²¹
mɛ³³|t‘ɪ̠²²|ᴀ²¹t‘ɪ̠³³|nɪ̠²¹
xo³³mᴀ⁵⁵|pe¹³|ts‘ɣ¹³mɣ³³nɣ³³|çi̠³³
mi³³|t‘a²¹|pɷ³³|tsɒ³³
mie⁴⁴|t‘ɔ⁵³||nɔ¹³
mie̠²¹|pie̠²¹|də³³|tsᴀ²¹
ʔmi³³|ʔnɑ⁵⁵|du̠²¹ 或 lɣ³³|ʔnɪ²¹
ʔnṳ̃¹³|dᴀi⁵⁵||tu̠¹³nei⁵⁵
mi³³|t‘e³³|bɛ³³|ne̠²¹
mi³³|t‘ᴀ³³|tu̠³³|nᴀ²¹
tʂ‘ɩ³³mi³³|t‘a³³|au̠²¹|na²¹
mi³³gʌ²¹|t‘ɛ³³|mʌ³³t‘ɛ³³|ne³³ne⁵⁵k‘ɪ⁵⁵tɣ³³
mi²¹|t‘iɛ³³|a²¹t‘iɛ³³|zɩ³³
m̥i²¹|t‘ɔ³³|a²¹t‘ɔ³³|zɩ³³nɛ⁵⁵
me²¹|t‘e³³|duɪ³³|ne²¹
mie̠²¹|t‘iɛ³³|dɣ³³|nie̠²¹
mie̠²¹|t‘iɛ̠³³|dɣ³³|nie²¹
mie̠²¹|bie²¹|tɣ³³|tsɒ²¹
mi³³|t‘i̠³³|lɣ³³|nɪ̠²¹'''}
p=Path('data/ocr/D690_693_visual_readings.tsv')
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,t in rows.items():
  rr=t.splitlines();assert len(rr)==28
  for r,line in enumerate(rr,1):
   v=line.split('|');w.writerow([n,f'{r:02}']+v+([''] if len(v)==3 else []))
