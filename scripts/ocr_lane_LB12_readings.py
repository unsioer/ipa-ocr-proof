# -*- coding:utf-8 -*-
from pathlib import Path
import csv,json
raw={653:'''ɬu̠⁵⁵|ko̠³³|t‘o̠²¹
ɬu̠⁵⁵ 或 lu̠⁵⁵|t‘u²¹|t‘u̠²¹
ɬy̠⁵⁵|nd‘ɔ²¹|t‘u̠²¹
tɬ‘u̠²¹|t‘u̠³³|t‘u̠³³
ɬə⁵⁵|ndz‘i̠³³|ndz‘i̠³³
ɬe⁵⁵|ndzɪ³³|ndzɪ³³
lu̠⁵¹|tɕ‘u³³|tɕ‘u³³
dlu̠³³|bɣ³³|bɣ³³
ɬæ̠⁵⁵|t‘u³³|bə³³
lᴀ⁵⁵|bo̠⁵⁵|bo̠⁵⁵
t‘ɯ³³|t‘u²² 或 ɣu̠²²|t‘u²²
lɛ̠³³|du¹³|du¹³
li⁵⁵|t‘o̠²¹|t‘o̠²¹
biu⁴⁴|du⁵³|ndze¹³
ɬɛ̠²¹|t‘u³³|t‘u³³
ʔlɪ̠²¹|t‘o²¹|t‘o²¹
lɛ³³|t‘u⁵⁵|t‘u⁵⁵
lɛ⁵⁵|t‘o³³|t‘o³³
luᴀ²¹|t‘o³³|t‘o³³
lø²¹|t‘o³³|t‘o³³
dʑi²¹le³³|t‘o³³|t‘o³³
lɪ̠⁵⁵|d‘o³³|t‘ɔ³³
lɪ̠⁵⁵|gu̠³³|t‘u̠³³
ɬᴀ̠²¹|t‘u³³|
ɬa̠²¹|t‘u̠³³|t‘u̠³³
t‘ɛ²¹|t‘u³³|t‘u³³
ɬer̠²¹|t‘u³³|t‘u³³
lᴇ|t‘o³³du⁵⁵|t‘o³³''',654:'''ndʑ‘u̠⁵⁵p‘o̠²¹|tʂɿ³³|mb‘u̠⁵⁵ 或 ŋu̠²¹|pe³³ 或 mu²¹
dʑi̠⁵⁵p‘u̠²¹|tʂɿ³³|bu̠³³|pe³³
ndʑ‘y⁵⁵p‘u̠²¹|tɕe³³|mb‘y⁵⁵|pe³³
ndʑ‘u²¹bu⁵⁵|tɕi³³|go³³|mo³³
ndʑ‘u̠¹³bə³³|tɕi⁵⁵|pu̠⁵⁵|mo²¹
ʑɑ³³ŋgu³³|tʂɣ¹³|ndl¹³|tsɣ¹³
do⁵¹|tɕi⁵¹|dʑɿ̠²¹|m̩³³
dzɔ²¹pu̠³³|tʂi³³|ŋɔ⁵⁵|mu³³
dʑə²¹³|tɕɪ⁴⁴|pu̠⁴⁴|mu̠²¹³
dʑi̠²¹|tɕi̠³³|ŋo²¹|mo²²
gu̠²¹|tɕi̠³³|ŋo²¹ 或 pu̠³³|mo²²
dʑᴀ̠⁵⁵|tɕe¹³|by¹³|tsɛ̠³³
|tɕi̠³³|ŋa⁴⁴|gu̠³³
|t‘o²¹|bo⁴⁴|mu¹³
ʑʅ²¹|tʂɪ̠³³|bu³³|mu²¹
ɣɑ²¹bu̠³³|tɕɪ³³|vi²¹|ʔu̠⁵⁵
pu̠³³|tɕy⁵⁵|dzɪ²¹|m̩¹³
ɕi̠⁵⁵gə²¹mi̠³³|tɕɪ̠³³|bu̠²¹|pɪ̠³³
ʂʅ²¹liɛ̠²¹|tɕie³³|du̠²¹|pi⁵⁵
ta²¹dze²¹|tɕi³³|ta²¹|pe⁵⁵
gɔ⁵³|tɕi⁵⁵|kæ³³|mv̠³³
g‘u⁵⁵|tɕɛ³³|sɪ³³|tsɪ̠⁵⁵
gu̠⁵⁵|tɕɛ³⁵|sɪ̠³³|dɛ³³
go³³|tɕi³³|bu³³|gu²¹
dzo²¹zɪ̠²¹|tɕi³³|bu³³|mu²¹
ʑʅ̠²¹|tɕi³³|bu³³|mu²¹
zɪ̠²¹|tɕi³³|bu³³|mu²¹
ɣɑ²¹po³³|tɕi³³|vi²¹|ʔm̩⁵⁵pi⁵⁵''',655:'''ʂo̠²¹|nd‘e⁵⁵|ndʑ‘ɣ̠²¹
ʂo̠²¹|de⁵⁵|dʑɣ̠²¹
ʂo̠²¹|nd‘e²¹|ndʑe̠²¹
tsɣ²¹|nd‘ɪ⁵⁵|ndʑ‘o̠³³
kə²¹|nd‘a⁵⁵|ndʑ‘ə̠³³
ʂo⁵⁵|tsɪ³³|ty³³
t‘ɯ²¹|du̠²¹|pi⁵¹
tsɯ³³|dɣ²¹|gu̠³³
ɣᴀ⁵⁵|tɪ̠²¹³|tɪ⁴⁴
ku̠²²|du̠²¹|dʑo̠³³
ʑi̠²¹|tɛ³³|gu̠²²
tsɛ̠³³|dɔ¹³|dʑu⁵⁵
ts‘o²¹|tɕɪ⁵⁵|bɪ¹³
mu¹³|ŋgia²¹|ŋgo⁴⁴
ɣə̠³³|tʂ‘ə²¹ 或 tie̠²¹|t‘u²¹
pi⁵⁵|ta²¹|gu̠³³
tʂ‘ɛ³³|tɛ⁵⁵|gu̠⁵⁵
t‘u²¹|də²¹|gə³³
pi⁵⁵|dy²¹|dṵ²¹
pe⁵⁵|du̠²¹|ta²¹
pi³³|dɣ⁵³|tʂ‘v̠³³
ʑi⁵⁵|ts‘ɪ̠⁵⁵|g‘uɛ³³
k‘ɣ³³ʑɣ²¹|ts‘ɪ̠⁵⁵|bɛ³³
gu²¹|te̠²¹|t‘ɯ²¹
ɣɣ̠³³|tie̠²¹|t‘ɯ²¹
ɣɣ³³|tie̠²¹|t‘ɯ²¹
ɣɣ³³|tsɣ̠²¹|t‘ɯ²¹ 或 t‘ᴀ³³
pi⁵⁵|dy²¹|gu̠³³''',656:'''bə²¹|xo̠⁵⁵ 或 ts‘e⁵⁵|bu³³|ŋo̠²¹
bə²¹|ts‘e⁵⁵|bu³³|ŋu̠²¹
ʑu̠²¹|ts‘e⁵⁵|k‘o⁵⁵|k‘o⁵⁵
ʑu̠²¹|xɛ⁵⁵|dʑo̠²¹|dʑo̠²¹
dʑo̠²¹|xə⁵⁵|dʑo̠²¹|dʑo̠²¹
bo²¹ 或 ʑe³³|k‘u⁵⁵|k‘u⁵⁵|k‘u⁵⁵
xu̠³³|tʂɔ³³|do⁵¹|do⁵¹
ɕe²¹|te⁵⁵|kɔ̠²¹|kɔ̠²¹
ʑu̠³³ 或 bo̠²¹|tsu³³|du̠²¹|du̠²¹
ʑu̠³³ 或 bu³³|mɛ³³ 或 dʑu̠³³|ɬu³³ 或 dzo²¹|ɬu³³
bu̠²²|du̠²¹|tʂ‘o̠²¹|du²²
ᴀ³³ŋᴀ̠³³ni̠³³|ni¹³zo¹³tso³³|te³³|no¹³xᴀ⁵⁵
sɪ⁵⁵|nu³³|ʔu³³|ʔu³³
se¹³|p‘ia⁵³|tø⁴⁴|tø⁴⁴
bᴀ²¹ 或 ker³³|bᴀ²¹|der³³|fu̠³³
ka²¹|tɕ‘y²¹|k‘ɯ⁵⁵|xo³³
dʑᴀ³³|tɕ‘y²¹|dʑᴀ³³|xu̠⁵⁵xu̠³³
do³³|ɕi⁵⁵ 或 do³³|do³³|xo³³
dʑɑ̠⁵⁵|ts‘y²¹|do³³|do³³
ts‘ɯ²¹|dʑu̠²¹|do³³|dʑɑ̠⁵⁵
ʂω³³|mω³³|k‘ɣ⁵³|hω³³dzʌ³³
di⁵⁵|fu²¹|k‘ua⁵⁵|vu³³
ʑu̠³³|ʂi̠²¹|p‘a⁵⁵|p‘a⁵⁵
zu³³|ba²¹|dɛ³³|
zɑ̠³³bᴀ²¹|dʑu³³|bu³³dɛ³³|
k‘ɣ̠²¹|bᴀ²¹|fu̠³³|
tsᴀ²¹|tu³³|ter³³ 或 tɕ‘i²¹|
nu⁵⁵|tɕ‘y²¹||'''}
p=Path('data/ocr/D630_633_visual_readings.tsv')
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,txt in raw.items():
  rows=txt.splitlines(); assert len(rows)==28
  for i,line in enumerate(rows,1):
   v=line.split('|');w.writerow([n,f'{i:02}']+v+['']*(4-len(v)))
