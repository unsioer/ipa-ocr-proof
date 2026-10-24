# -*- coding: utf-8 -*-
import csv
from pathlib import Path
P=Path('data/ocr/C293_296_visual_readings.tsv')
def put(page,text,mode='a'):
 lines=text.splitlines();assert len(lines)==28,(page,len(lines))
 with P.open(mode,encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t')
  if mode=='w':w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for i,line in enumerate(lines,1):
   a=line.split('|');w.writerow([page,f'{i:02}']+a+['']*(4-len(a)))
put(316,'''dzo²¹ ʂə⁵⁵ ʑi²¹|ʂo³³ mu²¹|ʂᴀ̠²¹ ʂʅ³⁵mu²¹|ʂo³³mo̠²¹mu²¹
dzo²¹ ʂə⁵⁵ ʑi²¹|ʂo³³ mu²¹|ʂᴀ̠²¹ ʂʅ³⁵mu²¹|ʂo³³mo̠²¹mu²¹
tɕ‘e̠²¹ ʑi³³|ʂo³³ mɣ²¹|ʂᴀ̠²¹ çi³³mɣ²¹|ʂo³³mo̠²¹mɣ²¹
tɕ‘ɪ³⁵ ʑi²¹|ʂu³³ mu⁵⁵|ŋɑ̠³³ zo²¹ çɪ³³|tɕu³³ m̩²¹ m̩²¹
tɕ‘ie²¹ ʑi²¹|ʂu⁵⁵ muɯ²¹||mu⁵⁵ ʂu⁵⁵muɯ²¹
dzo¹³ t‘u¹³tʂo¹³ ʑi²¹|ʂo¹³ mi²¹|ʂɑ³³ ʂi³³ mi²¹|po³³ ku⁵⁵ mi⁵⁵
tɕ‘i̠³³ zʅ³³|zɒ̠³³ m̩³³|xɒ̠³³ ʂɒ³³ m̩³³|pɒ³³ ku̠³³ m̩³³
tɕ‘ɪ²¹ ɬe³³ zi̠²¹|ʂɒ³³mɑ³³mu³³|ʂɒ²¹zɒ²¹ʂɒ²¹çɪ²¹|ʂɒ³³pu²¹mu³³
tɕ‘ær̠²¹³ ʑɪ̠²¹³|ʂu⁴⁴ muɯ̠²¹|ŋᴀ³³zo̠²¹ muɯ²¹|tɕɪ⁴⁴m̩²¹muɯ̠²¹
tso²²xɛ⁵⁵ʑi²²|xo³³ mu̠³³|xo³³zo²¹mu̠³³|xo³³mo²²mu̠³³
dzo²²tɕɪ⁵⁵ʔɪ²²ʑi̠²²|xo³³ mu²²|zo²² mu²²|xo³³mo²²mu²²
k‘o̠³³ ʑe̠³³|xo̠³³ mi¹³|ɣo⁵⁵ zu̠²¹mi¹³|ko²² be̠²¹ mi¹³
tɕ‘i²¹ tsa⁵⁵ʑi²¹|ʔɒ⁵⁵ xɒ³³ mu³³|za²¹ zu³³mu³³|sɒ³³bɑ³³ mu³³
xaŋ⁴⁴ ʑe¹³|doŋ⁴⁴ p‘ei⁴⁴|doŋ⁴⁴ p‘ei⁴⁴|du⁵³ p‘ei⁴⁴
tɕ‘e²¹ ʑi²¹|ʂo⁵⁵ mu²¹||zɪ⁵⁵mu³³mu²¹
dzɑ⁵⁵hu²¹ɣɯ⁵⁵|ʂɑ⁵⁵ dʑi²¹||ʂɑ⁵⁵ m̩²¹mu³³
dzo¹³ k‘o³³ xuɯ¹³|ʂo¹³ m̩³³|zɪ¹³ m̩³³|ʂu⁵⁵muɯ²¹ m̩³³
dzo³³ ʑi³³|ʂo̠³³ muɯ³³|ʂo̠³³ xo³³ muɯ³³|ʂə̠³³nə̠³³muɯ³³
dzu⁵⁵ zɪ⁵⁵|ʂu⁵⁵ zu²¹ my³³|zu̠³³ my³³|ɑ⁵⁵nɑ⁵⁵ʂu⁵⁵my³³
hia³³ ʑi³³|ʂu⁵⁵ mu̠³³||a⁵⁵ta²¹ʂu⁵⁵mu³³
dzɑ³³ hi³³|ʂʌ³³ mv̠³³|mv̠³³lɑ³³ mv̠⁵⁵|zɣ³³ mɣ⁵⁵ mv̠³³
tʂ‘ɣ³³ zɪ³³|ʂa³³ mo⁴⁴|xa⁵⁵ʂʅ³³mo²¹|pɒ³³ ku²¹ mo²¹
tʂ‘ɣ³⁵ ʑi³³|ʂa³³ mo³⁵|ʂo²¹ mo²¹|ɪ⁵⁵ mu²¹ mo²¹
|||
|||
|||
|||
|||''','w')
put(317,'''ŋg‘o³³ ʔᴀ³³ŋᴀ̠⁵⁵|dzo³³ du³³|dzo³³ lu³³
go³³ŋᴀ̠⁵⁵|dzo³³ du³³|dzo³³ lu³³
ŋg‘o³³ᴀ⁵⁵bə̠³³|dzo³³ du³³|dzo³³ du³³
ŋg‘u³³pɒ³³pɒ³³|dzu³³dɣ³³no⁵⁵n̩³³|
ŋg‘u³³pə²¹pə²¹|dzu³³ duɯ⁵⁵|dzu³³ duɯ⁵⁵
ŋgu³³pɑ³³pɑ³³|dzu³³ du³³|dzu³³ du³³
ʔa̠²¹k‘a̠²¹ʔɯ̠⁴⁴|dzɑ̠²¹ dṳ²¹|dzɑ̠²¹ dṳ²¹
qɒ³³ pɒ²¹|dzɒ²¹ tu³³|dzɒ²¹ tu³³
gu²¹pᴀo⁴⁴pᴀo⁴⁴|dzɪ³³ du⁴⁴|dzɪ³³ du⁴⁴
go²¹p‘ᴀ²²dʑe̠²¹|dzo²¹ to²²|dzo²¹ li²²dzo²¹go²¹
go²¹ pᴀ³³ pᴀ²²|dzo²¹ do²²no²¹ɣo²²|dzo²¹do²²no²¹ɣo²²
go³³ pᴀ̠³³ pᴀ̠³³|dzo¹³ dɣ̠²¹|dzo¹³ dɣ̠²¹
gɒ³⁵ pe⁵⁵|dzɒ⁴⁴ du²¹|dzɒ⁴⁴ du²¹
ŋgɔ²¹ pie⁵³||
go³³ɬɛ̠²¹||
ɣo²¹ʔnɑ⁵⁵pa³³|dzɑ²¹ lu⁵⁵|
go²¹ k‘ᴀ³⁵pᴀ³³|dzo²¹ lo²¹ pu⁵⁵|
go²¹ pu⁵⁵|dzo²¹ du³³|dzo²¹ du³³
gu²¹ piɑ³³||dzu²¹ hyu³³
gu²¹ piɑ³³|dzu²¹lu⁵⁵pu³³|dzu²¹ lu⁵⁵ pu³³
gɑ²¹ k‘ɑ²¹ ɣæ³³|dzɑ²¹ dʑæ²¹|xɑ³³
g‘ɣ³³ tɕi⁵⁵|dzɣ³³ du³³|dzɣ³³ du³³
gɣ³³ fu³³|dzɣ³³ du³³|dzɣ³³ du³³
||
||
||
||
||''')
put(318,'''ʔᴀ²¹ dʑᴀ̠³³；dzo²¹|tʂ‘i⁵⁵|ndʑ‘ɔ³³|tʂ‘e²¹
ʔᴀ⁵⁵ mə²¹|tʂ‘ʅ⁵⁵|dʑᴀ³³|tʂ‘ɣ²¹
mᴀ³³ mᴀ³³|tɕ‘e⁵⁵|ndʑ‘ɒ³³|tɕ‘e̠²¹
tɕ‘i⁵⁵|tɕ‘i⁵⁵|ndʑ‘o³³|tɕ‘ɪ²¹
mə⁵⁵|tɕ‘i⁵⁵|ndʑ‘ɔ³³|tʂ‘ɔ²¹
dʑɑ³³|tʂ‘ɣ⁵⁵|ndʑo̠³³|tʂ‘e²¹
dʑɒ³³|tɕ‘i̠²¹|dʑo̠²¹|tʂ‘ɯ̠³³
tsɒ²¹|tʂ‘i²¹ tsɒ²¹|tsɒ²¹ tɕe²¹|tʂ‘i²¹ tsɒ²¹
tɕ‘ɪ²¹|tɕ‘i̠²¹ nᴀ⁵⁵|tɕ‘ɪ̠²¹ dʑᴀ³³|muɯ³³ tɕ‘ɪ⁵⁵ tɕ‘ɪ²¹
tso²²|no̠²¹ çi³³ tso²²|ni⁵⁵ ɬu̠³³ tso²²|mu²¹ tɕi²¹ tso²²
dzo²²|nuɯ̠³³ n̩ɪ³³ dzo²²|n̩ɪ⁵⁵ ʔu²² dzo²²|mu²¹ tɕ‘i²¹ dzo²²
dzo³³|tɕi¹³ dzo¹³|dzɒ³⁴ dzo¹³|ts‘ɒ³³ dzɒ¹³
dzɒ²¹|xuɯ⁵⁵ dzɒ²¹|xuɯ⁵⁵ dzɒ²¹|k‘i̠⁴⁴ dzɒ²¹
mu⁴⁴|mu⁴⁴ tɕ‘i⁴⁴|mu⁴⁴ dʑaŋ²¹|mu⁴⁴ tɕ‘a¹³
dʑo̠²¹|mu³³ çe⁵⁵ dʑo̠²¹|dʑo̠²¹ dʑe³³ dʑo̠²¹|mu³³ ts‘ɪ²¹ dʑo̠²¹
dzɑ⁵⁵|dzɑ⁵⁵ tɕ‘i²¹|dzɑ³⁵ ʑi³³|dzɑ⁵⁵ wu²¹
dzo³³|dzo³³ tɕ‘i¹³|dzo³³ dʑi⁵⁵|dzo³³ dʑu̠³³
a⁵⁵ me̠²¹|dzo³³ ts‘ʅ²¹|dzo³³ dʑe̠³³|dzo²¹ tʂ‘ʅ²¹
dzu⁵⁵|dzu⁵⁵ dʑɑ²¹|dzu⁵⁵ tʂ‘ʅ²¹|dzu⁵⁵ tʂ‘u⁵⁵
dzu⁵⁵|na²¹ nuɯ⁵⁵ dzu⁵⁵|dzu⁵⁵ tʂ‘ʅ²¹|ŋ²¹ tʂ‘ʅ²¹ dzu⁵⁵
dzɑ²¹|dzɑ³³ tʂ‘ʅ²¹|dzɑ²¹ ʑʌ⁵⁵|dzɑ²¹ pv̠⁵⁵
dza³³|xo³³ tʂ‘o⁴⁴|ʂa³³ vu²¹|ts‘ɪ̠⁵⁵ tʂ‘o⁴⁴
dza³³|tʂ‘o²¹ tʂ‘o³⁵|ndʑo̠³³ dza³³|dʑo̠²¹ dzɣ³³
dzo²¹|||
dzo²¹|||
dzo²¹|||
ᴀ⁵⁵mie̠²¹|||
dzɑ⁵⁵|||''')
put(319,'''ʑi̠⁵⁵ tʂ‘e²¹|ʔᴀ³³ tʂᴀ̠⁵⁵|ko³³ ŋɣ̠⁵⁵
|ʔᴀ⁵⁵ tʂᴀ̠⁵⁵ʑi²¹|ʔᴀ⁵⁵ ŋɣ̠⁵⁵
|tɕ‘e̠²¹ tʂᴀ̠⁵⁵|
sɪ³³ ndʑ‘o³³|tɕ‘i⁵⁵ ɦ‘o³³|
so²¹ ndʑ‘ɔ³³|mə⁵⁵ ɦo³³|mə⁵⁵ ŋe̠¹³
|dzo²¹ tʂɑ¹³|
zɪ̠⁵⁵ tʂ‘ɯ̠³³|dʑɒ³³ xo²¹ tɕi⁵⁵|ku³³ pɒ³³
sɣ³³ tsɒ²¹|ʂɒ³³ çɪ²¹|tsɒ²¹ ŋi⁵⁵
çᴀo⁵⁵ ʑɪ̠²¹³|ᴀ̠²¹ nær³³|ᴀ̠²¹kə⁵⁵
ʑu̠²¹ tʂ‘i²²|tso²² nᴀ̠²²|tso²² ŋo̠⁵⁵
çᴀo³³ ʑɪ²¹|vu²² nᴀ³³|dzo²² ŋɯ⁵⁵
xɒ³³dzɒ³⁴do¹³|dzo¹³ ɛ¹³|dzo³³ ku³³ pᴀ³³
ʑi⁴⁴ tɒ⁵⁵ dzɒ²¹|dzɒ²¹ ʑe³³le³³mɒ³³|ʔa³³ ŋo⁵⁵
çɒ⁴⁴ ʑe¹³|mu⁴⁴ bie⁴⁴|mu⁴⁴ tʂ‘u⁵³
|tɕ‘e²¹ tɕe̠²¹|ᴀ⁵⁵ ŋə̠²¹ kə³³
ɣɑ⁵⁵tʂu̠²¹ʂɑ⁵⁵m̩²¹pu³³|dzɑ⁵⁵ hu²¹|ko³³ ba³³
ʑɛi⁵⁵ tin¹³|dzo⁵³ xṳ²¹|
|dzo³³ xɑ²¹ ʑi³³|ɑ⁵⁵lu²¹ ŋə⁴⁴
|dzu⁵⁵ hiɑ²¹|ko³³ pᴀ³³
tɕ‘i²¹ hiɑ²¹|dzu⁵⁵ hiɑ²¹|a⁵⁵ lə²¹ lə²¹
dzɑ²¹ pv̠³³ zɑ³³dzʌ³³|dzɑ³³ hi³³|tʂ‘ʌ ko⁵⁵ p‘i⁵⁵
si³³ dza³³|ho³³|ko⁵⁵ pa⁵⁵
si³³ dza³³|ho³³|dza³³ ku̠³³ pa³³
||
||
||
||
||''')
