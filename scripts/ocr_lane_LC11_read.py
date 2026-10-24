# -*- coding: utf-8 -*-
from pathlib import Path
import csv
p=Path('data/ocr/D606_609_visual_readings.tsv')
a='''ho²¹p‘i⁵⁵|ŋu̠²¹|tço̠²¹；tʂ‘o̠³³
p‘i²¹|to̠²¹|tʂ‘u̠²¹
ndʑə̠⁵⁵|ɲɤ²¹|
ndʑ‘ɛ̠²¹|mu̠³³|
|mu³³ɦi⁵⁵|tʂo̠³³
|mi³³hi¹³hi¹³|tçe³³
xɔ³³|ṃ⁵¹|tʂ‘o⁵¹
dʑɔ̠²¹|mu³³|kuᴀ̠²¹
ʂᴀo²¹³|ɬɪ⁴⁴|kuᴀ̠²¹³
dʑᴀ̠²¹|mu̠³³|tʂ‘u̠³³ 或 tʂu̠³³
dʑᴀ̠²¹|ɬi²²|kuᴀ̠²¹
|mi⁵⁵|tçu¹³
dzɔ²¹|mi̠²¹|tso³³
||ka²¹
dʑɛ̠²¹|ɬi⁵⁵|ku̠³³
va²¹|c‘y⁵⁵|ko³³
|k‘y⁵⁵|
çi⁵⁵|dʑa̠²¹|tʂ‘o̠³³
biᴀ²¹|mø³³|kuᴀ²¹
p‘iau²¹|do³³|kua⁵⁵
mv⁵⁵hɑ³³tʂ‘ɤ³³|mɤ³³hɪ³³mv̠⁵⁵|tʂ‘ω³³
tsɪ̠⁵⁵|dɔ³³|tç‘ɔ³³
tsɪ̠³³|p‘u̠³³|ku̠³³
dʑᴀ²¹|ɬe⁵⁵|ku³³
dza²¹|mu̠³³|tsu̠³³
dzɛ²¹|（mu³³）xe³³|tsu̠³³
p‘ie²¹|ɬi⁵⁵|k‘u̠³³
ti²¹|tʂ‘a³³|ko³³'''
b='''ŋu̠²¹ 或 tʂ‘o̠²¹|mu³³dɘ̠⁵⁵|mu³³ku²¹|mu³³ʂɔ²¹
kɔ̠²¹ 或 tʂ‘u̠²¹|mu³³dɘ̠⁵⁵|mu³³ku²¹|mu³³ʂo̠²¹
tʂu̠²¹|dɘ̠⁵⁵|my³³ku²¹|my³³ʑu̠²¹
nu̠³³|mu³³ɬu̠²¹|ṃ³³ku³³|ṃ³³nd‘i²¹
tʂo̠³³|mu³³ku³³|mu³³ku³³|mu³³mb‘ə³³
tçe³³|mi³³dɐ¹³|mi³³tçy³³|mi³³kue³³
tʂo⁵¹|ṃ¹²ʑi³³|ṃ²¹ʔə²¹|ṃ²¹tʂa⁵¹
kuᴀ̠²¹|mu²¹ɬɤ⁵⁵|mu²¹tsɔ³³|mu²¹gṳ²¹
kuᴀ̠²¹³|dær²¹³|mu³³ku³³|kæ³³
tʂ‘u̠³³ 或 kuᴀ̠²¹|mu²¹zi³³|mu²¹du̠²¹|mu²¹ʂᴀ̠³³dᴀ²¹
kuᴀ̠²¹|ᴀ³³mu²¹luɪ̠⁵⁵|ᴀ³³mu²¹tu̠²¹|mu²¹ʂᴀ̠²²dɛ²¹
tçu¹³|mi¹³le̠³³|mɤ¹³t‘ɤ̠³³|mɤ¹³lɛ¹³
|mu⁴⁴ʑi²¹ʑi²¹|mu⁴⁴ɣu⁴⁴ɣu⁴⁴|mu⁴⁴te³³te³³
ka²¹|mo²¹mia⁵³tçe⁵³|mo²¹t‘ui⁴⁴mɛ¹³|mo²¹t‘ui⁴⁴dy⁴⁴
kuᴀ²¹|mu³³ɬə̠²¹|mu³³tu²¹|mu³³der³³
ko³³|ɑ⁵⁵ṃ²¹ba²¹|ɑ⁵⁵ṃ²¹wu²¹|ṃ²¹de²¹
kuᴀ²¹|ᴀ⁵⁵ṃ²¹bɛ⁵³|ṃ²¹gṳ³³tsɛ⁵⁵|ṃ²¹gṳ³³tsɛ⁵⁵
tʂ‘o̠³³|ba̠²¹|ɑ⁵⁵mu²¹lu̠²¹|ɑ⁵⁵mu²¹t‘a̠³³
kuᴀ²¹|ᴀ⁵⁵to²¹tʂʅ³³|mɤ²¹t‘y²¹|mɤ²¹pᴀ³³
kua¹³|ŋ²¹dzɪ̠²¹bia²¹|ŋ²¹tu²¹（tu²¹）|tʂa⁵⁵li²¹tsɪ³³ta²¹
tʂω³³|mɤ³³ʑi²¹dʑʌ³³|mv³³kɔ³³lo³³mɤ³³|
tç‘ɔ³³|mu³³ɬi⁵⁵|mu³³ku³³|mu³³tsɪ³³dzɛ³³
ku̠³³|mu³³ɬi⁵⁵|mu³³ku³³|mu³³tsɪ̠³³dzɛ³³
ku³³|mu³³ne̠³³tç‘i³³|mu³³tu²¹|mu³³ʂᴀ³³k‘ɛ³³
kᴀ²¹|mu³³ɬɤ̠²¹|mu³³tu²¹|mu³³tsa³³ 或 mu³³dɛ³³
ku³³|mu³³niɛ³³tç‘i³³|mu³³tu²¹|mu³³tsɛ³³
kuᴀ²¹|ṃ³³ɬɤ̠²¹|mu³³tɤ²¹|mu³³ter³³
ko³³|ɑ⁵⁵ṃ²¹ba²¹|ṃ²¹dɛ²¹|ṃ²¹dɛ²¹'''
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,s in [(629,a),(630,b)]:
  for i,l in enumerate(s.splitlines(),1):w.writerow([n,f'{i:02}',*l.split('|'),*([''] if n==629 else [])])
c='''mi³³tʂ‘e³³|bo̠²¹|ŋg‘u̠⁵⁵
mi³³tʂ‘e³³|du̠⁵⁵|tsᴀ³³
mi³³tç‘e³³|si⁵⁵|ŋg‘u̠⁵⁵
mi³³ɬɛ²¹|tɭɑ̠²¹|tɭɑ̠²¹
mi⁵⁵mb‘i²¹|si̠¹³|t‘ɔ²¹
mi¹³lɤ³³|（ȵi²¹ndʑi²¹）ndʑe̠¹³|ŋgɤ¹³
mi³³ʔə³³|lio⁵⁵|tç‘ə⁵¹
mi³³tçɪ²¹|tʂɔ⁵⁵|tɬe⁵⁵
mi⁴⁴nei³³|dʑær²¹³|t‘ᴀ⁵⁵
mi³³tç‘i²¹|te̠⁵⁵|te̠⁵⁵
mi³³ŋu²²|tɪ̠⁵⁵|tɪ̠⁵⁵
ŋɔ̠²¹|ndzɪ²¹|to¹³
mi³³ŋu³³ŋu³³|ka⁵⁵|ka⁵⁵
mie¹³dʑe¹³|ki¹³dʑi¹³|dzaŋ⁵³
mi⁵⁵lu̠³³|ti̠²¹|ti̠²¹
mi⁵⁵ʔn̠³³|dʑɪ̠²¹|ʔø³³
|gṳ⁵³|t‘ᴀi⁵³
mi³³li³³li³³|me̠³³kɛ̠³³|ŋo̠³³
mi⁵⁵dzɪ⁵⁵ʔɪ³³||ʔõ̠³³
mi̠⁵⁵li̠²¹mi̠³³|ʂʅ¹³|tʂ‘a³³
mi²¹lɤ̠⁵⁵|mɤ⁵⁵ʑi²¹tʂω³³|tʂ‘e⁵⁵
mu³³lɪ³³|ȵɛ³³dzɪ³³sɪ³³dz‘ɔ³³|g‘u⁵⁵
mu³⁵lɪ̠³³|dzɔ³³|gu⁵⁵
mi⁵⁵lu³³|dʑɛ³³|te̠²¹
mi⁵⁵lu̠³³|tsɤ̠³³ 或 dzɛ²¹|tie̠²¹
mi⁵⁵lu³³|nie³³ts‘ɤ³³|tie̠²¹
mi⁵⁵lɤ³³|ts‘ɤ³³|tᴀ̠²¹
mi⁵⁵lo³³||dʑi²¹'''
d='''du̠³³ 或 do̠³³|do̠²¹|ȵᴀ̠²¹|t‘ə̠²¹
du̠²¹|du̠²¹|ȵᴀ̠²¹|tʂʅ²¹
du̠⁵⁵|ɣɔ³³|ȵᴀ̠²¹|tsᴀ̃⁵⁵
du̠⁵⁵|ɣɛ³³|tɭ‘ɛ³³|pi̠³³
do̠³³|dʑi³³|hɑ³³do̠³³|xa⁵⁵
ʑy¹³|（ʑi²¹）die³³|hɑ³³|
ʑɛ⁵⁵|ʔə¹²|tʂʅ³³|tʂa⁵¹
bo²¹|ʑɛ²¹|ɬe³³|tsɛ⁵⁵
lo³³|dær²¹|hᴀ³³|nær³³
bo²¹|fᴀ̠²¹|ɬe̠³³|pi̠⁵⁵
bu²¹|ɣɛ²¹|lɪ̠²²|tsᴀ̃³³
ze̠³³zᴀ¹³|ʑe̠³³ʑi¹³|ʑe̠³³ts‘o̠³³|ʑe̠³³ts‘ɛ¹³
zɪ⁴⁴|lo³³|gi²¹|tçe³³
tç‘a⁵³|ʑe¹³zø¹³|ŋgui¹³|tç‘ie⁵³
lie²¹ 或 ʂə³³|ɣer³³|xie³³|t‘ɛ̠³³
la³³|ʑe²¹|tsɪ⁵⁵ 或 tsɪ⁵⁵fi³³|tsa³³çy²¹
lo³³|ɣɛ¹³|tsɪ¹³|
ʑi³³|vɛ²¹|tsu̠³³|pa³³
ʑi⁵⁵|dʑʅ²¹|tsu̠⁵⁵|
ʑi²¹|dʑʅ²¹|tsu⁵⁵|tsaŋ⁵⁵
zω̠³³|zi̠²¹dzɤ³³|tsɪ³³|ʑi²¹ŋ⁵⁵
zʅ³³|dɔ³³|dz‘ɪ³³|pie³³
bi³³|zi¹³du̠³³|ʑi³³gɤ³³|p‘i̠⁵⁵
ʑɛ³³|dʑɤ³³|dçi²¹|t‘ᴀ³³
sɤ³³|ɣɛ³³|xie̠³³|t‘ɛ³³
zɛ̠³³|ɣɛ³³|xie̠³³|t‘ɛ³³
lɛr³³|pu³³|xᴀ̠³³|t‘ɛɤ³³
ʑi̠²¹|çᴇ²¹|tsɪ⁵⁵|tsaŋ⁵⁵'''
with p.open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for n,s in [(631,c),(632,d)]:
  for i,l in enumerate(s.splitlines(),1):w.writerow([n,f'{i:02}',*l.split('|'),*([''] if n==631 else [])])
