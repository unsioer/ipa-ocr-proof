# -*- coding: utf-8 -*-
import csv
from pathlib import Path
readings={228:'''ɣᴀ̠²¹ bo̠²¹ tʂ‘ɪ²¹|bo̠³³mo̠³³|lɔ²¹ li⁵⁵ t‘ɔ²¹ do̠²¹|ɦᴀ²¹ tsi̠⁵⁵
bo̠³³ mo̠³³zo³³|bo̠³³mo̠³³mo̠²¹||ɦᴀ̠²¹ tsi⁵⁵
|bu̠²¹||ɦᴀ̠²¹ nᴀ̠²¹tsi̠⁵⁵
bu³³|bu³³ ɣɛ³³|ʔɯ³³ p‘ɛ⁵⁵|ɦɑ̠³³ tsi²¹
bo³³|bo³³|ʔɯ³³ dɯ̠¹³|ɦa³³ na³³ tsi¹³
|mo¹³ die³³|ŋu³³ ndɣ⁵⁵|hɑ³³ tsɪ¹³
ʔə²¹ do⁵¹|ʔə²¹ do⁵¹|nuɯ⁵⁵ kuɯ⁵¹lɑ⁵¹|
qɛ²¹tsi⁵⁵mɑ³³|qɛ²¹ tsi⁵⁵ z̠ɛ²¹mɑ³³|o⁵⁵qo²¹qɛ²¹|he³³ le²¹ tsi⁵⁵
bu³³ tɕæ⁵⁵|bu³³|ɯ⁴⁴dæ̠²¹³dæ³³|ᴀ⁴⁴nu⁵⁵
bu̠³³ ts‘ɪ²¹ zo²¹|bu̠³³ mo³³|o⁵⁵ pe̠⁵⁵|xe̠³³le̠²¹tsi̠⁵⁵
bu²²so²²zo²¹|bu²²ɣɛ²¹mo²²|lᴀ²¹lɪ⁵⁵t‘u̠²¹|ᴀ³³tsi̠⁵⁵
mu⁵⁵bu⁵⁵zo¹³|mu⁵⁵bu⁵⁵z̠i¹³|ʔi̠³³ tɛ̠⁵⁵|ko̠⁵⁵ndzɪ³³
bo̠²¹ zᴅ⁴⁴|bo̠²¹ts‘a⁴⁴mᴅ³³|ʔɪ̠⁵⁵gɑ⁴⁴gɑ⁴⁴|ʔa⁵⁵dz̠i³⁵mᴅ²¹mi⁵⁵
|dzoŋ¹³ du¹³|gui²¹ z̠ɔ¹³|i̠⁴⁴ loŋ⁵³
|bu³³ mu⁵⁵|ᴀ⁵⁵li⁵⁵ t‘u⁵⁵|xie³³ dzɪ³³
||ʔvu̠²¹ vi²¹|na³³ts‘a²¹
|gɛ³³xy³⁴mo³³||
dzɪ²¹tɕ‘e³³|dzɪ²¹ ne̠³³mo³³|vu⁵⁵ gu̠ɯ̠²¹|xe̠³³ tsi⁵⁵
|||huᴀ³³ tsɪ²¹
dɑ⁵⁵ p‘u̠⁵⁵ zu²¹|bɑ⁵⁵p‘u̠⁵⁵tʂ‘a²¹|lɛ⁵⁵pa³³t‘əu¹³|hua³³mia³³tsɪ²¹
|dω³³ gæ³³|dzʅ²¹ lɑ⁵⁵kɑ³³|hɑ³³ tsi⁵³
bᴅ²² ma³³|tsɪ³³ ts‘ɪ²² zɣ³³|ʔo³³ pu³³|fɛ³³ tsɪ⁵⁵
dz̠i³⁵ ɬɪ³³||o³³ pu³³|hɛ³³ tsɪ⁵⁵
dzɪ²¹kɛ⁵⁵|p‘ɣ²¹mo²¹|ᴀ²¹li²¹du³³|xe³³ne̠³³dzɣ²¹
dz̠i²¹kɛ⁵⁵|pu̠³³mu⁵⁵|lᴀ⁵⁵li³³t‘u⁵⁵|xie̠³³dz̠i²¹
dzʅ²¹kɛ⁵⁵|pu̠³³p‘ɣ²¹mo²¹|ᴀ⁵⁵li³³t‘u⁵⁵|ᴀ⁵⁵nu²¹
zᴀ³³nᴀ³³sɪ³³|bu³³xɣ⁵⁵|ᴀ⁵⁵li³³t‘u³³|xᴀ³³tɕi²¹
|z̠ɛ²¹||''',229:'''k‘o³³|ndʑ‘ə²¹|vi̠²¹ lo̠²¹ nᴀ̠²¹
k‘o³³|dɣ²¹|vi̠²¹ lu̠²¹ nᴀ̠²¹
k‘o³³|ndʑ‘ɣ²¹|vᴀ⁵⁵gu̠³³ lu³³
k‘u³³|ndʑ‘ɛ²¹|vi̠³³ li²¹gu²¹
ku³³ na³³ mu⁵⁵|ndɚ²¹|vi̠³³ lu²¹tʂɯ⁵⁵
k‘u¹³|nde²¹|
ṇ⁵¹ ne⁵¹|li³³|vi⁵¹lio⁵¹ tu̠³³
sᴅ²¹ ne̠³³|tɬɛ̠²¹|zo̰²¹ si²¹ t‘u²¹
mæ⁵⁵|bu³³ z̠ɪ⁴⁴|bɪ⁴⁴ bɪ⁴⁴
dzo̠²¹ ne̠³³ zo²¹|tɛ²²|tsɛ⁵⁵ tsɛ⁵⁵zo²¹
n̠ɪ̠⁵⁵ n̠ɪ²²|bu²² zi̠²²|bi³³ bi³³
tsɪ¹³|biᴀ³³|mɣ¹³ ve̠⁵⁵
dz̠i⁵⁵ɕi⁵⁵mɑ²¹mi⁵⁵|gi²¹|ʔa⁵⁵ vi̠²¹ do²¹
mu⁴⁴ nɔ⁴⁴|bie¹³|
ʂo²¹mie²¹|der²¹ z̠i²¹|
tʂʅ³⁵|vi⁵⁵|nɑ⁵⁵ do³³
tʂʅ⁵⁵|dzɪ²¹|
xo²¹ ne̠³³|bi³³ z̠i³³|no³³tʂ‘ʅ³³ no³³bi̠³³
p‘u²¹nᴀ²¹|bɪ⁵⁵|z̠ye³³ lu̠³³
su²¹|bi⁵⁵|ŋ²¹kɑ⁵⁵li⁵⁵bi⁵⁵
sɣ³³|dzɪ⁵⁵|k‘ɪ⁵⁵ z̠ʌ³³dω³³
k‘ni³³|dz̠‘i³³|ma⁵⁵ma³³
p‘o³³|dz̠i³⁵|na²¹ ma³³
so²¹|no⁵⁵bu̠ɯ̠³³z̠i³³|ᴀ³³bi⁵⁵
so²¹mie²¹|ɬᴀ⁵⁵z̠i⁵⁵|ɕi⁵⁵bi⁵⁵
so²¹me̠²¹|ɬᴀ⁵⁵z̠i⁵⁵|ᴀ⁵⁵ɕi⁵⁵
so̠²¹nᴀ̠²¹|ɬᴀ⁵⁵z̠i⁵⁵|pi⁵⁵pi⁵⁵
|dzɪ⁵⁵|ɣɑ⁵⁵lu³³'''}
with Path('data/ocr/C205_208_visual_readings.tsv').open('w',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for page,s in readings.items():
  for i,l in enumerate(s.splitlines(),1):w.writerow([page,i]+(l.split('|')+['']*4)[:4])
