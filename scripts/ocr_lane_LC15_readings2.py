# coding:utf-8
import csv
from pathlib import Path
rows={721:'''zɣ³³tʂ‘ə³³|k‘ɣ²¹|k‘ɣ²¹
zɣ³³tʂ‘ə³³|k‘ɣ²¹|k‘ɣ²¹
k‘ɛ²¹|k‘ɛ²¹|k‘ɛ²¹
zɣ³³tʂɛ²¹|k‘uɪ²¹|k‘uɪ²¹
tie̠⁵⁵tʂə²¹|k‘ə²¹|k‘ə²¹
zɣ³³tʂ‘e³³|tɕ‘e¹³|tɕ‘e¹³
ʐuɪ²¹k‘ui̠³³|k‘ui̠³³|k‘ui³³
zɣ²¹ʑe³³|nɣ²¹(vɣ²¹)|zɪ³³
zə³³tɪ³³ts‘ei³³|k‘ə̠²¹³|k‘ə̠²¹³dɪ⁵⁵
zi²²|vɛ²¹|zi²²
ʑo³³tɕ‘ɛ²²|vuɪ²¹|k‘uɪ²²
|k‘ᴀ³³|tɕe̠²¹
ŋɪ⁵ʑi³³ʔu³³|vuɪ³⁵vuɪ⁴⁴|k‘uɪ²¹tɕɪ³³
mɛ³³moŋ⁴⁴|ma¹³|
zə̠³³tʂ‘er²¹|k‘uɪ²¹|k‘uɪ²¹
y²¹kṳ⁵⁵|ʑi⁵⁵|ʑi⁵⁵
tɕin³³ʑy¹³|xuɪ³³ɣuɪ²¹zei¹³|zei¹³
zɪ³³ɣo³³zə²¹|zɪ³³|zɪ³³
zy²¹pṳ⁵⁵|ʂɩ²¹tsɛ⁵⁵zi̠⁵⁵|k‘uɪ⁵⁵
zuɪ²¹pṳ⁵⁵|ze⁵⁵|ze⁵⁵
k‘ɣ⁵³|k‘ɣ³³|k‘ɣ³³
k‘o³³|gu³³|gu³³k‘o³³
zi³³ʂo³³|gu⁵⁵k‘o³³|gu³⁵k‘o³³
ʑo⁵⁵çɛ⁵⁵|k‘ɣ²¹|k‘ɣ²¹
zɣ³³ʑe²¹|k‘ɣ²¹|k‘ɣ²¹
z‘ɣ³³ʑe²¹|k‘uɪ²¹|k‘ɣ²¹
zɣ³³ts‘ɛr²¹|k‘ɣ²¹|k‘ɣ²¹
ʑy²¹ku⁵⁵|ʑi⁵⁵|ʑi⁵⁵''',722:'''dzə̠⁵⁵lo̠⁵⁵|ŋuɪ²¹|tɕɔ³³|vɣ²¹ 或 ɣə²¹
lu̠⁵⁵|ʂə²¹||
n̥i²¹so³³lu̠⁵⁵|tᴀ²¹t‘o²¹||
lu̥²¹|ʔu⁵⁵no̠²¹no̠²¹|tɕo³³|
lo̠¹³|ta²¹kə⁵⁵||k‘ə²¹
lie¹³|ts‘uɑ¹³tsɑ³³||
lo⁵⁵|mə³³çi̠³³|tɕo²¹|
lo̠²¹|mɛ̠²¹çɛ̠²¹|tʂi²¹|vɣ²¹
lu⁵⁵xu̠²¹³|mæ³³ʂæ³³|tɕɪ̠²¹|və̠̃²¹
ŋu⁵⁵lu̠²¹nu³³|mᴀ³³xɛ³³|tɕi²¹|vɛ²¹
tʂɛ̠²¹lu̠²¹|mɛ²²xɛ³³|tɕɪ²¹|vuɪ²¹
lu³³|xᴀ̠⁵⁵|tɕi̠²¹|tɕi̠²¹
lo⁴⁴tɕɪ³³|k‘ɒ²¹nɒ³³|no²¹|vuɪ³³
liu⁴⁴lɔ⁴⁴|moŋ⁴⁴|nɔ¹³|ma¹³
lu̠²¹|mer³³ʂɛr⁵⁵|tʂ‘uᴀ̃⁵⁵|vɔ²¹
ʔlo²¹|mɑ²¹hi⁵⁵tʂ‘ɩ²¹ɟy²¹|tɕi¹³|veŋ²¹
lu⁵⁵lᴀ³³|tʂ‘ɩ²¹gu³³||mᴀ²¹lṳ³³
lo̠⁵⁵lo̠²¹|nɛ²¹nɛ²¹|dzɪ³³|zɪ³³
lo²¹guɪ⁵⁵ᴀ⁵⁵|ts‘ɪ²¹tɕi²¹|tʂɩ³³|zi̠⁵⁵
p‘ɑ³³lo²¹lo²¹||ɣuɑ²¹|ze⁵⁵ 或 uɪ²¹
lɔ³³gʌ³³|tɕ‘ɪ⁵³kæ³³mʌ⁵³mɷ³³gᴀ²¹|ʑi²¹zɩ²¹mɣ⁵⁵|nɣ⁵⁵mɣ⁵⁵dzᴀ̠⁵⁵
lo⁵⁵sa⁵⁵|a⁴⁴n̥o³³ma³³|li⁵⁵dz‘ɣ³³|gu³³
lu̠⁵⁵dʑɪ³³lu̠⁵⁵|a³³ho³⁵||
lu̠²¹|çɛ⁵⁵|dzi²¹|
lu̠²¹||tɕe̠²¹|
lu̠²¹|mɛ²¹sɛ⁵⁵|tɕi²¹|
lu̠²¹|mer³³sɛr⁵⁵|ʑo²¹|
ɑ²¹lo²¹lo²¹|dʑy²¹||''',723:'''sᴀ̠⁵⁵ma²¹suɪ²¹|tɕ‘ɔ⁵⁵dʑɔ³³; dʑɔ²¹se⁵⁵|ɣo³³kɣ³³
||ɣo³³kɣ³³
sᴀ̠⁵⁵sɪ²¹mᴀ²¹de³³|tsu⁵⁵tsu⁵⁵ʑᴀ̠²¹|
mɑ³³mɑ⁵⁵ʑɑ³³|mɑ³³|ɣu³³fu³³
də²¹də⁵⁵|ma³³ma⁵⁵|ni̠³³gi̠³³
|nɪ³³so²¹|
ʂɩ³³çi⁵¹çi⁵¹|çi²¹çi⁵⁵|ʔa²¹liɒ̠³³ʐuɪ²¹
me³³me³³|ɬuɪ³³sɪ̠²¹|ɣɒ²¹t‘u²¹
mᴀ³³sᴀ⁵⁵sᴀ³³|ɬɔ̠²¹³su̠²¹³|vu³³tuɪ⁵⁵xu̠²¹³
dɛ³³dɛ³³mi²¹mi²¹|li⁵⁵li⁵⁵kuɪ²²kuɪ²²|ɣo²¹dzo²¹
du²¹tᴀ⁵⁵tᴀ⁵⁵|tsɛ̠²¹nɛ³³|ɣo²¹fɪ³³
||
tɕi³³çi³³çi³³|ʑe²¹xo³³na⁵⁵xo³³|xɒ²¹ɒ⁴⁴fei³⁵
tʂu⁴⁴tʂuŋ⁵³||
tə³³lə²¹lə²¹|ʂo²¹|ɣo³³guɪ³³
k‘u³³ts‘u³³ts‘u³³|xɑ³³gṳ²¹ʂɩ²¹|ɣɑ²¹tʂɪ̠³³
ᴀ³³di²¹di²¹|ᴀ⁵⁵nᴀ⁵⁵pei⁵⁵|ɣo²¹t‘i⁵⁵
ti³³di³³di³³||ɣo²¹t‘u̠²¹
ŋ²¹ʐɑ²¹||sᴀ²¹ts‘ɪ̠²¹
ŋ²¹di̠³³di̠³³|dzʌ⁵⁵dzɑ⁵⁵ŋ²¹dzʐɑ⁵⁵|
tʂʌ³³lɣ³³ʂɩ³³||ɣɑ³³t‘ɣ⁵⁵
bu⁴⁴a⁴⁴dʑɛ³³k‘ɣ²¹a²¹tʂɣ²¹|dʑo³³sa³³|ɣɣ³³tʂ‘ɩ³³
so³³k‘o³³k‘o³³|dzɪ̠³³ma³³|ɣuɪ³³dzɣ³³
tʂ‘u³³tɕ‘i³³|so²¹lᴀ²¹|ɣo³³ŋᴀ³³
tɣ³³lɣ²¹lɣ²¹|xᴀ²¹dʑe̠²¹dʑe̠²¹|ɣo³³ŋᴀ³³
tɣ³³xᴀ²¹xᴀ²¹|dzᴀ²¹so²¹|ɣo³³ŋᴀ³³
dɣ³³tɕ‘i³³tɕ‘i³³|k‘o⁵⁵nᴀ⁵⁵zᴀ³³|ɣo³³gɣ³³
tɕin⁵⁵tɕin⁵⁵pɑŋ⁵⁵pɑŋ⁵⁵|ɑ²¹xu²¹çi⁵⁵|''',724:'''pᴀ̠⁵⁵k‘ᴀ̠²¹|ko̠³³tɕo̠³³|tɕi²¹; puɪ̠⁵⁵; nɣ̠²¹|kɔ³³bɔ⁵⁵
pᴀ̠³³k‘ᴀ̠²¹|ko̠³³tɕo̠³³||gɔ⁵⁵
k‘ᴀ̠²¹|kɒ³³tʂɒ³³|tɕi²¹|
ʂu³³|nu⁵⁵ʂu³³|dzɛ̠²¹ŋg‘uɪ³³|go⁵⁵
mo²¹ʂu⁵⁵|tu³³ʂu⁵⁵|ŋg‘uɪ³³|gɔ⁵⁵
tsɣ¹³k‘ɑ⁵⁵|dʑo²¹ʂu³³|dʑi̠³³dɣ⁵⁵dʑi̠³³ndʑe̠³³|sɪ³³go⁵⁵
xa⁵⁵|xa⁵⁵|dʐu̠²¹|k‘u³³çi³³
ʂɒ⁵⁵|ʂɒ⁵⁵|dze̠²¹|k‘o³³lo³³mɑ³³
no⁵⁵ʂu³³|no⁵⁵ʂu³³|gu³³|nɪ³³go̠²¹
xo⁵⁵|k‘o³³xo⁵⁵|tʂᴀ̠⁵⁵ 或 gu³³|k‘o⁵⁵lo²¹
xo⁵⁵|xo⁵⁵|lo³³ʂi²¹tsi²¹|ni³³k‘o³³
xo̠³³|xo̠³³||çi¹³k‘o̠³³
sɒ⁵⁵|sɒ⁵⁵|ts‘ɷ³⁵ts‘ɷ⁴⁴|k‘ɷ⁴⁴du²¹
||lu⁵³bi⁴⁴|
tɕ‘e³³|ko⁵⁵tɕ‘e³³|dze̠²¹|k‘oŋ³³
ʂa²¹|ʂa²¹|k‘ɣ̣³³|kɑ⁵⁵fṳ⁵⁵
ʂo⁵³|ʂo⁵³|xuɪ¹³ɣuɪ²¹ʔə³³|xo¹³
ɣo²¹t‘u̠²¹|ʂo⁵⁵|kɛ²¹lɛ̠²¹|kɑ³³bo³³
pi⁵⁵ʂu²¹|ʂu̠²¹|dzɩ⁵⁵ʔɪ³³|kɑ⁵⁵lɑ⁵⁵k‘oŋ³³
pe⁵⁵ʂu²¹||tɕi²¹|k‘oŋ³³k‘oŋ³³li²¹
pi⁵⁵xɑ³³|n̥ʌ⁵⁵kɷ³³|gæ³³|kɔ³³bɷ³³
tsɪ̠⁵⁵tɕ‘ɛ³³|ʂɣ³³|lɛ⁴⁴nɛ³³|ko³³du³³
ɣuɪ³³|ɣuɪ³³sɣ³³|lɛ¹³nɛ³³|ko³³bo¹³
ɣo³³ŋʌ³³|k‘u³³|dze̠²¹|po³³
na²¹tɕ‘e²¹|ko⁵⁵tɕ‘e³³|dze̠²¹|k‘o³³gᴀ²¹
mu²¹tɕ‘iɛ³³|so⁵⁵|dze̠²¹|po³³p‘ie⁵⁵
mu²¹ts‘ᴀ³³|k‘o⁵⁵ts‘ᴀ³³|tsᴀ̠²¹|k‘o³³
ʂa²¹|ʑɛ⁵⁵ʂa²¹|ɛ̃³³di²¹hi³³|k‘oŋ³³'''}
with Path('data/ocr/D698_701_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,t in rows.items():
  rr=t.splitlines();assert len(rr)==28
  for r,line in enumerate(rr,1):
   v=line.split('|');w.writerow([n,f'{r:02}']+v+([''] if len(v)==3 else []))
