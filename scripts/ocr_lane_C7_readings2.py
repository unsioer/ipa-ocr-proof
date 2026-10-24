# -*- coding: utf-8 -*-
import csv
from pathlib import Path
f=Path('data/ocr/C273_276_visual_readings.tsv')
p=296
s='''ʑe³³ bɤ³³ tɕ‘ɔ³³|tʂo̠³³|do̠³³ dʑo̠³³|ɣɔ⁵⁵ mi³³
lɣ⁵⁵ bɤ²¹ tɕ‘ɔ²¹|dzo²¹ hə²¹|do̠³³ dʑo̠³³|vᴀ⁵⁵ mi³³
li̠⁵⁵ bɛ³³ nd‘ɤ³³||dɒ³³ dʑɒ³³|ɣɒ⁵⁵ mi³³
lu̠³³ bɤ²¹ mi³³|dzu³³ ɦ‘ɛ³³|du³³ dʑi³³|ɣo⁵⁵ mi³³
lo̠¹³ bo²¹ mi⁵⁵|dzu²¹ ɦə²¹|dʑi³³ dʑə⁵⁵|ɣo⁵⁵ mi⁵⁵
ɣo⁵⁵ tɕ‘e⁵⁵ dzu²¹|dzo²¹ tu³³ hi²¹|de³³ dʑe³³|ɣo⁵⁵ mi³⁴
m̥²¹ bə³³ li̠³³|dʑɒ³³ k‘ɒ³³ ki³³ bə²¹|gə³³ mɒ³³|ʔo²¹ k‘ɯ̠³³
ŋɒ⁵⁵ puɯ²¹ mɿ³³|kɒ²¹ he²¹|dɛ²¹ tɕɛ²¹|k‘i²¹ li³³
lo⁵⁵ bə̠²¹³ mɿ⁴⁴|dzu̠²¹³ tei³³ do̠²¹|du³³ dʑɿ²²|o̠²¹ tʂᴀ³³ mɿ⁴⁴
lu̠²¹ po²² mi³³|i³³ sᴀ²¹ çi̠⁵⁵ duɯ²¹|dᴀ²¹ tʂɛ²²|guɯ³³ k‘ɯ²²
lu̠²¹ buɯ²² mi³³|dzɒ²² tuɯ²² du²¹|dɛ²¹ gɛ²²|vɯ²¹ tɕɿ̠⁵⁵ mɿ³³
tɕ‘u⁵⁵ bu̠²¹ mɛ̠³³|ts‘ᴀ̃³³|ti¹³ ʑi̠²¹|ɣɒ¹³ mɛ̠²¹
luɯ⁴⁴ buɯ²¹ mi³³ xɒ⁵⁵|tsɒ³³ mɒ³³ kɯ⁵⁵ ʑi³³|duɯ²² gi²¹|gɒ⁴⁴ ts‘ɯ²¹
te⁵³ ɣɔ¹³|zɔ¹³ pɑ⁴⁴|mu⁴⁴ ta⁴⁴|ɣɑŋ²¹ k‘ø¹³
lu̠²¹ bə²¹ ter⁵⁵|bᴀ³³ xie²¹|dʑe²¹ die²¹|go²¹ tɕ‘e²¹ kᴀ⁵⁵
||nɑ⁵⁵de²¹gɑ⁵⁵du⁵⁵|wu⁵⁵ mi⁵⁵
m̩⁵⁵ be³³ m̩⁵⁵ di²¹|||ɣᴀ³³ m̩²¹
ts‘ɑ³³ mɑ³³ xu̠ɯ³³ gɛ³³|ni⁵⁵ ka̠³³|dɛ²¹ gɛ³³|vɑ²¹ mi³³
ʔɿ²¹ dzo³³ k‘uᴀ³³|dzu⁵⁵ tɕi³³ gɑ⁵⁵|guᴀ⁵⁵dzo³³|ʑɑ²¹ mi⁵⁵
li²¹ dzo³³ tɕ‘i⁵⁵|tʂ‘o³³ lo³³kuɯ³³ tuɯ⁵⁵|ka⁵⁵ dzo³³ tʂ‘o³³|ʑɑ²¹ mi⁵⁵
lɣ⁵³ bæ²¹||dʑᴀ²¹ pæ³³|ɣɒ³³ k‘e²¹
ti²¹ bo³³|dza³³ tsi⁴⁴ d‘ɤ³³||ts‘i⁴⁴ du³³ tsɿ³³ dɤ³³
tɭi²¹ bo³³|dza³³ tsi³⁵ dɤ³³|di³³ xo³⁵|xo³³ gu³⁵
lu̠²¹bɤ²¹mi⁵⁵|tɕ‘e²¹k‘ɤ̠³³|tɕ‘e²¹ɬɤ̠²¹du²¹|go²¹tɕ‘e²¹
tɤ²¹bɤ²¹mi⁵⁵|bᴀ³³|dʑe²¹die²¹|go²¹tɕ‘e²¹ɣᴀ²¹mi⁵⁵
lu̠²¹bɤ²¹mi⁵⁵|bᴀ³³xe²¹|dʑe²¹de²¹|go²¹tɕie̠²¹
lu̠²¹bɤ²¹mi⁵⁵|bᴀ³³|dze²¹dᴀ²¹|go²¹tɕ‘i̠²¹
mo²¹pᴇ⁵⁵||tɕ‘y⁵⁵|ɣu²¹mi⁵⁵'''
with f.open('w',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|')])
p=297
s='''tʂ‘ə̠²¹；tɕe²¹|ɬɔ²¹ 或 bɤ³³|ɣᴀ̠³³ bɤ³³
ʔᴀ⁵⁵ tɕe²¹|bɤ³³|ʑᴀ̠³³ bɤ³³
tʂ‘ə̠²¹|bɛ²¹|ɣᴀ̠²¹ bɛ³³
tʂ‘ɛ̠³³|n̩³³ bɤ³³|ŋɑ̠³³ bɤ³³
mu⁵⁵ t‘ie⁵⁵|ɬɔ²¹|ŋa³³ bə⁵⁵
tʂ‘e³³|ɬo²¹|ɣɑ³³ bie³³
mɒ³³ ʂɒ̠³³ t‘i̠³³|lu³³|ʑi⁵¹ lu³³ pu̠ɯ³³
tʂ‘ɒ³³ qɒ²¹|ŋu²¹ puɯ²¹|ʑe²¹ puɯ²¹
tʂ‘ær³³ p‘ei⁴⁴|n̥ɿ³³ bə⁴⁴|ŋᴀ³³ bə⁴⁴
tʂ‘ᴀ̠³³ t‘o⁵⁵|bo³³|ʑe̠³³ bo³³
ᴀ⁵⁵ tʂ‘ᴀ²²|buɯ²²|ʑɿ²² buɯ²²
tɕu⁵⁵ ts‘ᴀ⁵⁵ ɣo⁵⁵|ni¹³ bu̠²¹ n̥ᴀ̠³³|ɣo⁵⁵ n̥ᴀ̠³³
k‘i̠⁴⁴ bɑ⁴⁴|ni⁴⁴ ʑɿ³³|za²¹ ʑɿ³³
pa⁴⁴ pi²¹|niu²¹ du⁴⁴|ʔɔ²² zoŋ¹³
mo⁵⁵ pie³³|n̥i̠³³ bə²¹|ʑe³³ bə²¹
c‘y⁵⁵|by⁵⁵|by⁵⁵
mo¹³ pᴀ⁵⁵|ᴀ³³ ni²¹ by³³|ᴀ³³ ʑi⁵⁵ by³³
k‘ə³³ bə²¹|ŋɯ²¹ xɿ³³|ʑe³³ xɿ³³
tɕ‘y⁵⁵ bu²¹|by⁵⁵|ʑᴀ⁵⁵ by⁵⁵
li²¹ pa³³|a⁵⁵ ɣuɑ²¹ buɯ⁵⁵|ʑɑ³³ buɯ⁵⁵
k‘æ²¹ tʂɯ³³|n̥i²¹ bɯ³³|ʑʌ⁵⁵ bɯ³³
xɒ⁴⁴ sɿ̠³³|lɤ³³ xo³³|ʑɛ³³ xo³³
xa¹³ sɿ̠³³|lɣ³³ xo³³|va³³ xo³³
ts‘a³³tɕ‘i³³|n̥ɤ³³xe³³|ʑe³³xe³³
bie̠³³bu̠³³|n̥i³³ɬᴀ²¹|ʑe̠³³bɤ²¹
tɕ‘ɛ³³bu̠³³|n̥i³³ʔɛ̠³³ɬɛ²¹|ʑe̠³³bɤ²¹
mo⁵⁵t‘ie̠⁵⁵tsᴀ⁵⁵|n̥i³³ɬᴀ̠²¹|zᴀ³³bɤ²¹
tɕ‘y⁵⁵ti³³|by⁵⁵|a⁵⁵ʑi³³by⁵⁵'''
with f.open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|'),''])
p=298
s='''ɣᴀ̠³³tɕ‘i²¹ t‘u²¹|ɣᴀ̠²¹tsu⁵⁵ du²¹（kᴀ̠²¹）|ɣᴀ̠²¹ k‘ᴀ̠³³|ŋᴀ̠³³ p‘ɤ³³
ʑᴀ̠³³tɕ‘i²¹t‘u²¹|ʑᴀ̠³³tsu⁵⁵ du²¹|ʑᴀ̠²¹k‘ᴀ³³ lu³³|ŋᴀ̠³³ p‘ɤ³³
ɣᴀ̠³³k‘i²¹ t‘u²¹||ɣᴀ̠²¹k‘ᴀ̠²¹|ɣᴀ̠²¹ k‘ᴀ³³
ŋɑ̠³³ tɕ‘i²¹|||
ŋɑ³³ kuɯ²¹||ŋɑ³³ k‘ɑ³³|ŋɑ³³ k‘ɑ³³
ɣɑ³³ tɕ‘i¹³|ɣɑ³³ bo¹³||ŋɑ³³ bo¹³
ʑi⁵¹ p‘ɯ̠³³|ʑi⁵¹ lə³³|ʑi⁵¹ lə³³|ŋɑ⁵¹ lə³³
ʑe²¹ ɬɒ²¹ puɯ²¹|ʑe²¹ puɯ²¹ kɒ²¹|ʑe²¹ p‘ɯ²¹|ŋe³³pu̠ɯ²¹
ŋᴀ³³ ku⁵⁵ tu̠ɯ²¹|ŋᴀ³³ lo⁴⁴ duɯ⁴⁴|ŋᴀ³³lo³³ duɯ⁴⁴|hᴀ³³ lo⁴⁴ duɯ⁴⁴
ʑe̠³³ tɕ‘i²² du̠³³|ʑe̠³³tso⁵⁵ to²²|ʑe̠³³tso⁵⁵ bo³³|xe̠³³ tso⁵⁵ bo³³
ʑɿ²² tʂ‘i²² tuɯ²²|ʑɿ²² pi⁵⁵ do²²|ʑɿ²² tso⁵⁵ buɯ²²|n̥ɿ³³ tso⁵⁵ buɯ²²
ɣo⁵⁵ tɕ‘e³³ dɤ³³|ɣo⁵⁵ tsu̠³³ n̥ᴀ̠³³|ɣo⁵⁵n̥ᴀ̠³³|ŋo¹³ bo̠¹³
za²¹ k‘i²¹|za²¹ tsu⁵⁵ du²¹|za²¹ buɯ⁴⁴ tuɯ³³|ɣa³³ zɒ⁴⁴ buɯ⁴⁴ tuɯ³³
ɣɔ⁴⁴ dɑŋ⁴⁴|ɣɔ⁴⁴ su⁵³|ɣɔ⁴⁴ su⁵³|ɣɔ⁴⁴ su⁵³
ʑe³³ ts‘ɿ²¹ bə²¹|ʑe³³ lo⁵⁵ tʂo̠²¹|ʑe³³ lo⁵⁵ bə²¹|xie³³ lo⁵⁵ bə²¹
ɑ⁵⁵ ʑɿ³³ fu̠³³ ty⁵⁵|ɑ⁵⁵ ʑɿ³³ loŋ tsɿ³³|ɑ⁵⁵ ʑɿ³³ce³³ ty⁵⁵|ɑ⁵⁵ nɿ̠³³ loŋ tsɿ³³
ᴀ³³ʑi⁵⁵ fu³³ ty⁵⁵|||
ʑe̠³³k‘ɑ³³ da³³|ʑe̠³³tsu⁵⁵ k‘ɑ̠³³ lu³³|ʑe̠³³k‘ɑ̠³³lu³³|ŋɑ̠³³k‘ɑ̠³³lu³³
ʑᴀ³³tʂ‘ɿ⁵⁵ ty⁵⁵|ʑᴀ³³tsu̠²¹ hyu⁵⁵|ʑᴀ³³tɕi³³ du̠⁵⁵|ᴀ̃³³by⁵⁵ hyu³³
ʑɑ³³ tʂ‘ɿ⁵⁵|ʑɑ³³tsu̠²¹lu⁵⁵pu³³|ʑɑ³³kuɯ³³ tuɯ⁵⁵|ʔia³³ hy⁵⁵tuɯ⁵⁵
ʑʌ⁵⁵ çi⁵⁵ k‘ɣ⁵⁵ tɣ³³|ʑʌ⁵⁵tɣ³³ lɣ³³|ʑʌ⁵⁵tɣ³³ lɣ³³|n̥ʌ⁵⁵ tɣ⁵³lɣ³³
ʑɛ³³ ts‘ɿ³³|ʑɛ³³ xa⁵⁵ du³³|ʑɛ³³ tsi²¹ du³³|n̥ɛ³³ tsɿ³³ tsi²¹ du³³
va³³ k‘ɤ³³|va³³ k‘ɤ³³|va³³ k‘ɔ³³k‘ɔ³³|hɛ³³ tsɿ̠³³ ba²¹ k‘a³³
ʑe³³tɕ‘i⁵⁵|ʑe³³lᴀ⁵⁵bɤ²¹|ʑe³³lᴀ⁵⁵tɕ‘e²¹|xɛ̠³³lᴀ⁵⁵tɕ‘e³³
ʑe̠³³tɕ‘i²¹tɤ⁵⁵|ʑe̠³³dzo²¹lo⁵⁵|ʑe̠³³lo⁵⁵bɤ²¹|xie̠³³lo⁵⁵bɤ²¹
ʑe³³tɕ‘i⁵⁵|ʑe³³tso²¹|ʑe³³lo⁵⁵bɤ²¹|xie³³lo⁵⁵bɤ²¹
zᴀ³³tɕ‘i²¹dɤ⁵⁵|zᴀ³³lo⁵⁵tso²¹|zᴀ³³lo⁵⁵bɤ²¹|xᴀ³³lo⁵⁵bɤ²¹
a⁵⁵ʑi³³kɛu⁵⁵ty⁵⁵|a⁵⁵ʑi³³tsᴇ³³ty⁵⁵|a⁵⁵n̩³³tɕᴇ³³ty⁵⁵|a⁵⁵n̩³³tɕᴇ³³ty⁵⁵'''
with f.open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|')])
p=299
s='''ŋᴀ̠⁵⁵tɕ‘i²¹t‘u²¹；ŋᴀ̠⁵⁵tɕ‘ɯ²¹|ʔo³³ li̠²¹|ʔu²¹ tsu²¹
tɕ‘i²¹|ʂᴀ³³ pᴀ⁵⁵|ʔu²¹ tsu²¹
ɣᴀ̠⁵⁵k‘i²¹ t‘u²¹|ɣo³³ n̥i⁵⁵|ɣo²¹ bɛ³³
tɕ‘i³³||kɒ²¹ lɒ²¹
ŋɑ³³ k‘i²¹|ʔɯ³³ ti⁵⁵|luɯ³³ bə²¹
ŋɑ³³ tɕ‘i¹³|ŋu³³ tɕ‘e³³|mo⁵⁵ tsɿ³³
p‘ɯ̠³³||ʔə̠²¹ t‘ɯ⁵³
ŋe³³ p‘ɯ²¹|o⁵⁵ dʑe²¹|o⁵⁵ k‘o³³
tɕ‘i²¹³|p‘ᴀ̠²¹³ tsɿ̠²¹|no⁴⁴ bə̠²¹
i³³ tɕ‘i²²|o⁵⁵ ti²²|o⁵⁵ t‘o̠³³
buɯ²²|ɿ⁵⁵ buɯ²¹|ɿ⁵⁵ t‘ɯ²²
ŋo¹³ n̥ᴀ̠³³|ʔi̠³³ tɛ̠³³|ʔi̠³³ tsu³³
ʑɿ³³ 或 k‘i²¹|ʔɿ⁵⁵ t‘o²¹ xɿ³³ mɒ³³|ʔɿ⁵⁵ tsu⁵⁵
dɑŋ⁴⁴|mo¹³ dze⁴⁴|mɔ¹³ tu⁴⁴
zie³³ ts‘ɿ²¹ bə²¹|ŋu³³ per⁵⁵|ŋu³³ k‘u³³
ce³³ ty⁵⁵|lɑ⁵⁵ bɑ²¹|ʔvu̠²¹ tsɿ²¹
ᴀ³³nᴀ⁵⁵ k‘ɯ³³|mɛ⁵⁵ m̥²¹ çi⁵⁵|m̥²¹ tsɿ²¹
ŋɑ̠³³ tɕ‘i³³|ni̠⁵⁵ du³³|vu⁵⁵ k‘ɑ²¹
ᴀ̃³³tʂ‘ɿ⁵⁵ ty⁵⁵|ŋ²¹gɑ²¹pɿ²¹hyu³³|du²¹ tsɿ⁵⁵
tʂ‘ɿ⁵⁵ tuɯ⁵⁵|ʂu²¹ tɕi̠³³|k‘ɑ²¹ t‘u⁵⁵
n̥ʌ⁵⁵ k‘ɣ³³|mæ³³ p‘æ³³|p‘v̠³³ lv̠²¹
n̥iɛ³³ tsɿ³³ ts‘ɿ³³|p‘a⁵⁵ tsɿ²¹|mo⁵⁵ tsɿ²¹
hɛ³³ tsɿ̠³³ k‘ɤ³⁵ k‘ɤ³³|ɔ³³ t‘ɛ³³|ɔ²¹ lu̠³³
xe̠³³zo³³tɕi⁵⁵|ʔu̠³³vɛ³³|ʔu̠³³pi²¹
xie̠³³tɕ‘i²¹bɤ²¹|ʔũ³³bɤ²¹|ʔũ⁵⁵k‘u³³
xie̠³³tɕ‘i⁵⁵|ʔũ³³ne̠²¹|ʔũ⁵⁵k‘u³³
xᴀ³³tɕ‘i²¹bɤ²¹|ʔũ³³bɛr⁵⁵|ʔũ⁵⁵k‘u³³
a⁵⁵n̩³³k‘ɯ⁵⁵ty⁵⁵|ʔo²¹t‘y³³|ʔu²¹tsɑ²¹'''
with f.open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|'),''])
