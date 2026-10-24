# -*- coding: utf-8 -*-
import csv
from pathlib import Path
batch='C285_288'
P=Path(f'data/ocr/{batch}_visual_readings.tsv')
rows308='''ts‘ɔ²¹ xɛ̠²¹；py̠⁵⁵tɕ‘e̠⁵⁵ne³³|tɕ‘e̠⁵⁵ ne̠³³ ʑᴀ⁵⁵；tɕ‘e⁵⁵ne̠³³kɣ²¹|tɕ‘e̠⁵⁵ ne̠³³ bo³³|tɕ‘e⁵⁵ ne³³ t‘ɔ²¹
|ʑᴀ̠⁵⁵|tɕ‘i⁵⁵ ny̠³³ bo³³|tɕ‘i⁵⁵ ny³³t‘ᴀ²¹
ts‘ɒ²¹ xɛ³³|tɕ‘e̠³³ ne̠²¹ke̠²¹|tɕ‘e³³ne²¹p‘e⁵⁵|tɕ‘e³³ne²¹t‘ɒ²¹
py⁵⁵ tɕ‘i̠²¹ ny³³|tɕ‘i̠²¹ ny³³ kɯ³³|tɕ‘i²¹ ny³³ bu³³|tɕ‘i̠²¹ ny³³t‘o²¹
pə¹³ tɕ‘i²¹ nə³³|tɕ‘i²¹ nə³³ kə³³|tɕ‘i²¹ nə³³ bu³³|tɕ‘i²¹ nə³³t‘o²¹
ʂi³³ dzɪ¹³|tɕ‘i⁵⁵ n̩i³³ tɕi³³|tɕ‘i⁵⁵ n̩i³³bo²¹ bo²¹|tɕ‘i⁵⁵ n̩i³³t‘o²¹
tʂ‘o²¹ xɛ⁵¹|k‘e⁵¹ ne⁵¹ ʑo̠²¹|k‘e⁵¹ ne⁵³ k‘ə³³|k‘e⁵¹ ne⁵¹ t‘u³³
ʂi⁵⁵ tʂ‘i²¹ nuɯ³³|tʂ‘i²¹ nuɯ³³ qɤ²¹|tʂ‘i²¹ nuɯ³³q‘ɯ²¹|tʂ‘i²¹ nuɯ³³t‘o²¹
po⁵⁵ tɕ‘i²¹ nə³³|tɕ‘i²¹ nə³³ʑo²¹|tɕ‘i²¹ nə³³ bu³³|tɕ‘i²¹ nə³³t‘o̠²¹³
po⁵⁵ tɕ‘e³³ no̠³³|tɕ‘e³³ no³³ʑᴀ⁵⁵ tsi³³|tɕ‘e³³ no³³i³³ bo²¹|tɕ‘e³³ no³³i³³ t‘u²²
puɯ⁵⁵tɕ‘i³³nuɯ̠³³|tɕ‘i³³nuɯ³³ʑᴀ³³ tsi²¹|tɕ‘i³³nuɯ̠³³ço²¹|tɕ‘i³³nuɯ̠³³t‘ʉ²²
tɕ‘e̠³³ t‘e³³ pᴀ¹³|tɕ‘e̠³³nu̠³³ kɣ⁵⁵|tɕ‘e³³nu̠³³ bɔ¹³|tɕ‘e³³nu̠³³ t‘ɒ²¹
ts‘a⁴⁴ xa²¹|k‘e²¹no²¹ti³³ko³³|k‘e²¹no²¹ʔa³³ga⁴⁴|k‘e²¹no²¹t‘ɯ³³
|||k‘e¹³to⁵³tɑŋ¹³
tʂ‘o²¹ xɛ²¹|ts‘ɪ⁵⁵ nə³³ ʑo̠²¹|ts‘ɪ⁵⁵ nə³³|ts‘ɪ⁵⁵ nə³³t‘ᴀ²¹
k‘ɯ⁵⁵ nɪ̠³³ t‘a³³|k‘ɯ⁵⁵ nɪ̠³³ʑo²¹|k‘ɯ⁵⁵ nɛ³³ bɑ²¹|k‘ɯ⁵⁵ nɪ³³ ti³³
k‘ɯ⁵⁵ ni⁵⁵ t‘ɛ³³||k‘ɯ⁵⁵ ni⁵⁵ bɔ³³|k‘ɯ⁵⁵ ni⁵⁵ ti³³
ts‘a²¹ xa²¹|tɕ‘i̠⁵⁵ nə³³ ʑo̠²¹|tɕ‘i̠⁵⁵ nə³³ bo²¹ mɪ⁵⁵|tɕ‘i̠⁵⁵ nə³³t‘ɑ³³pɛ³³
guᴀ³³ piɑ³³|||
fṳ⁵⁵ kua³³|xɛ²¹ ʑaŋ⁵⁵ tsɪ³³|tɕ‘i⁵⁵nə³³pian³³pian³³|tɕ‘i⁵⁵nə³³ ti²¹tsɪ³³
ge³³||ts‘ɣ³³nɣ⁵⁵dʑʅ²¹le³³|ts‘ɣ⁴⁴nɣ⁵⁵dɑ³³
ʂʅ³³ sɪ⁴⁴ niɛ³³|sɪ⁴⁴ niɛ³³ dʑ‘ɛ³³ du³³|sɪ²² niɛ³³ p‘i⁵⁵|sɪ⁴⁴ niɛ³³ xa⁵⁵
zʅ³³tɕi³³çɪ²¹||çɪ³³nɛ̥³³ bo³³|çɪ³⁵ nɛ̥³³ xa⁵⁵
ts‘o²¹xɛ²¹|tɕ‘i²¹ny³³ʑo̠²¹|tɕ‘i²¹ny³³bo³³|tɕ‘i²¹ny̠²¹t‘ᴀ²¹
ts‘ᴀ²¹ŋᴀ²¹|tɕ‘i⁵⁵xə³³ʑo̠²¹|tɕ‘i⁵⁵ny³³bo³³|tɕ‘i⁵⁵ny³³t‘ᴀ²¹
ts‘ᴀ²¹xɛ²¹|tɕ‘i⁵⁵nɣ³³ʑo̠²¹|ny³³bo³³|tɕ‘i⁵⁵ny³³t‘ᴀ²¹
ts‘ᴀo̠²¹xɛr̠²¹|||
|||'''
def put(page,text,mode='a'):
 lines=text.splitlines();assert len(lines)==28,(page,len(lines))
 with P.open(mode,encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t')
  if mode=='w':w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for i,line in enumerate(lines,1):
   a=line.split('|');w.writerow([page,f'{i:02}']+a+['']*(4-len(a)))
put(308,rows308,'w')
put(309,'''tɕ‘e⁵⁵ne³³tʂᴀ̠²¹|vᴀ̠²¹ tsɪ²¹|ʑi⁵⁵ mb‘e³³；go⁵⁵xɣ³³；xɣ²¹pɣ²¹
tɕ‘i⁵⁵ny̠³³tʂᴀ̠²¹||ʑi̠⁵⁵ b‘e³³
tɕ‘e̠³³ny³³tʂᴀ̠²¹||lo²¹ bo³³
tɕ‘i̠²¹ny³³tuɯ̠²¹tʂɑ̠³³||pi⁵⁵ tɒ³³
tɕ‘i²¹nə³³tɕa³³|ʂɯ²¹ ɦɔ²¹|mb‘ɔ³³
tɕ‘i⁵⁵n̩i³³tʂo²¹|vɑ²¹ tsi³³|ʑy³³ mbie⁵⁵
k‘e⁵¹ne⁵¹tʂɒ³³ʂʅ³³|k‘ɯ̠³³ fṳ⁵⁵|la²¹ bɒ³³
tʂ‘i²¹ nuɯ³³tɕi³³|uɒ²¹ tsi²¹|o³³ buɯ³³
tɕ‘i̠²¹ nə³³ tʂᴀ³³|vᴀ̠²¹³ tsɪ²¹|ᴀ⁴⁴ buɯ³³
tɕ‘e³³no³³i³³tɕe̠³³|t‘ᴀ⁵⁵ k‘o⁵⁵|dʑi̠³³xuɯ²¹ 或 i³³bu̠³³
tɕ‘i³³ nuɯ̠³³ tʂo²²|tʂ‘i²²dɛ²¹ puɯ̠⁵⁵|ᴀ⁵⁵ buɯ̠²²
tɕ‘e̠³³nu̠³³pi⁵⁵|tɕ‘e̠³³ pu̠³³|ʔi̠³³ bu⁵⁵
k‘e²¹ no²¹ tsa³³|duɯ³⁵ t‘ɯ²¹|gɪ³³ mɒ³³
k‘e¹³ to⁵³ pi³³|k‘e¹³ tu¹³|to⁴⁴
ts‘ɪ⁵⁵ nə³³tɕe̠³³|ts‘ɪ⁵⁵ po³³|guɯ²¹ xuɯ³³
k‘ɯ⁵⁵nɪ̠³³pa³³tʂɑ̠³³|k‘ɯ⁵⁵t‘u²¹|lɑ²¹ bɑ²¹
kuɯ⁵⁵ni⁵⁵pɛ³⁴tʂo¹³||mɛ⁵⁵ dzɪ⁵⁵
tɕ‘i⁵⁵nə̠³³çɛ⁵⁵tɕe̠³³|tɕ‘i³³ dɑ²¹|xɑ²¹ bi²¹
ts‘ɪ⁵⁵ ny³³ tʂu³³pɑ³³||dzɪ³³ ly⁵⁵
tɕ‘i⁵⁵nə³³tʂu³³|ua¹³ tsɪ³³|dʑy³³ ly⁵⁵
ts‘ɣ⁵⁵ mɣ⁵⁵ hæ̃⁵⁵|væ⁵⁵ tsɪ³³|lɑ³³ bɣ³³
sɪ⁴⁴ niɛ³³ tɕi³³po²¹|sɪ³³ po⁴⁴|ʔi⁵⁵ b‘o³³
çɪ³⁵ nɛ̥³⁵ tɕi²¹|çɪ³⁵ po³³|ɪ⁵⁵ po²¹
tɕ‘i²¹ny³³tɕe̠³³|tɕ‘i²¹dᴀ³³|gɛ²¹xɣ³³
tɕ‘i⁵⁵ny³³tɕe̠³³|tɕ‘i⁵⁵dᴀ³³|dzuɪ²¹xuɯ³³
tɕ‘i⁵⁵nᴀ³³tɕie³³|tɕ‘i⁵⁵po³³|guɪ²¹xuɯ³³
tɕ‘i⁵⁵nɣ³³tʂᴀ³³|tɕ‘i⁵⁵po³³|tsɿ̠²¹xɣ³³
||''')
put(310,'''ʑi⁵⁵ mb‘e³³ kɔ³³|ʑi⁵⁵mb‘e³³ko̠²¹|k‘ɔ³³ ɬu³³|so⁵⁵ lo³³
ʑi⁵⁵ be³³ kᴀ³³|ʑi⁵⁵ be³³ ku̠²¹|k‘ᴀ²¹ ɬu³³|so⁵⁵ lo³³ ku³³
lo²¹ bo³³ te̠²¹ku̠²¹|lo²¹ bo³³ te̠²¹ku̠²¹|k‘ɒ²¹ ɬu³³|so⁵⁵ lo³³
pi⁵⁵ tɒ³⁵tuɯ³³p‘ɯ³³|pi⁵⁵ tɒ³³ndʑ‘i²¹p‘u²¹|çi̠²¹ ɬuɯ²¹|su³³ lu³³ n̩³³
mb‘ɔ³³ tə³³ pu⁵⁵|mb‘ɔ³³ko̠³³ pu⁵⁵|xuɯ³³|mb‘ɔ³³nɪ̠³³
ʑy³³mbie⁵⁵no³³p‘o³³|ʑy³³mbie⁵⁵tɕe³³|çy²¹ t‘o²¹|ʑy³³ mbie⁵⁵ɬu¹³
la²¹ bɒ³³ k‘u³³|la²¹ bɒ³³t‘e⁵⁵|çi⁵¹|ʂɒ³³ lɒ̠³³
o³³ buɯ³³tɤ³³ tu²¹|o³³buɯ³³ʂuɯ³³tu³³|huɯ²¹ dɛ²¹|o³³buɯ³³ni³³mɑ³³
ᴀ⁴⁴ buɯ³³ k‘ɯ⁵⁵|ᴀ⁴⁴ buɯ³³mɪ²¹³ sɪ̠²¹|xuɯ³³|ᴀ⁴⁴ buɯ³³su⁴⁴lu⁴⁴
i³³bu³³to̠³³to²²|i³³ bu̠³³mɛ⁵⁵tsi³³|xuɯ²¹ bi²¹|su³³ lu²²ne̠²¹i³³bu̠³³
ᴀ⁵⁵buɯ̠²²tuɯ̠³³p‘o²²|ᴀ⁵⁵buɯ̠²²mɪ³³tsi²¹|nuɯ⁵⁵do²²t‘ᴀ⁴⁴tsi²¹|so³³ lo³³ᴀ⁵⁵buɯ²²
|||ᴀ³³ bɒ̠²¹
gɪ³³ mɒ³³ʔɒ³³nuɯ⁵⁵|gɪ³³ mɒ³³ʔa³³ko³³||sɒ³³ lɒ³³
to⁴⁴ dʑaŋ¹³|to⁴⁴ ni⁵³|xo⁴⁴|to⁴⁴ pu¹³
guɯ²¹ xuɯ³³ kə³³|guɯ²¹ xuɯ³³mie⁵⁵|kᴀ⁵⁵ tʂɑ̃n³³|guɯ²¹ kᴀ⁵⁵
lɑ²¹bɑ²¹li²¹tsɪ³³|lɑ²¹bɑ²¹mian⁵⁵tsɪ³³|k‘u²¹ du³³|
mɛ⁵⁵dzɪ⁵⁵ li²¹tsɪ²¹|mɛ⁵⁵dzɪ⁵⁵mi⁵⁵tsɪ²¹|lo²¹ bo³³|min²¹ by⁵⁵
kə³³ sə̠³³ tə̠³³ t‘i³³|tɕi²¹t‘e̠²¹tə̠³³t‘i³³|zɑ̥³³ çi̠³³ xɑ²¹ bɪ²¹|buɯ²¹ pə³³
||k‘ɑ²¹ dɑ⁵⁵|
dʑy³³ ly⁵⁵ kɑ⁵⁵ lɑ⁵⁵|dʑy³³ ly⁵⁵ ka²¹ dɑ²¹|t‘aŋ²¹ tsɪ³³|mian²¹ çi⁵⁵
|lɑ³³bɣ³³n̩i³³kv̠⁵³tɣ⁵⁵|tɕi⁵⁵ kɑ³³|
ʔi⁵⁵b‘o³³li³³tsɪ³³|ʔi⁵⁵b‘o³³miɛ¹³dʑ‘ɪ³³|ho²¹ b‘o²¹|sa⁵⁵ lo³³
ɪ⁵⁵po²¹k‘u³⁵nɣ̥³³|ɪ⁵⁵po²¹hi³⁵nɣ̥³³|ɣo²¹bo²¹k‘o³³lo³³|sa³⁵ ly³³
|||
|||
|||
|||
|||''')
put(311,'''dzə̠²¹ k‘ɔ³³|py̠⁵⁵ dzə̠³³|dzə³³ mo²¹ le̠³³
dzᴀ̠³³ t‘e³³|py⁵⁵ dzə⁵⁵|
k‘ɒ²¹ tse̠⁵⁵||
ko²¹ ts‘i̠²¹|ko̠²¹ ts‘i²¹|
lɔ̠³⁴ ɬɯ³³|k‘u²¹ tsi̠³³|xua²¹ çi²¹
||
ʑa̠⁵¹ p‘ɯ̠²¹|ʑa̠⁵¹ p‘ɯ̠²¹|ʑa̠⁵¹ p‘ɯ̠²¹ʑi⁵¹ʑa̠²¹
ɬu³³ t‘ɪ³³|puɯ²¹ dzɒ̠²¹|ᴀ³³tɕi⁵⁵puɯ²¹dzɒ̠²¹
ʂɑ̃²¹³ çɪ̠²¹||xuᴀ̠²¹ çɪ̠²¹
pᴀ̠⁵⁵ dzᴀ̠³³|çi⁵⁵pᴀ̠⁵⁵dzᴀ̠³³|bu²¹ dzᴀ̠³³
puɯ̠⁵⁵ ʑᴀ²²ʑᴀ²²t‘ɪ²²|puɯ̠⁵⁵ ʑᴀ²²|ʑᴀ²² t‘ɪ²²
ᴀ³³ zᴀ̠⁵⁵|p‘u¹³ zᴀ̠⁵⁵|tɕ‘i⁵⁵ zᴀ̠⁵⁵
ʑi⁴⁴ k‘i²¹|bu⁴⁴ dʑi⁴⁴|bu⁴⁴dʑi⁴⁴ʔa³³ʑi²¹mɒ³³
pu⁴⁴ si⁵³|k‘ɔ¹³ pu⁴⁴ si⁵³|pu⁴⁴ si⁵³ bia⁵³
zɛ̠³³|bə²¹ zɛ̠³³|xu̠ᴀ²¹ sɪ̠²¹
guɯ⁵⁵ fṳ²¹|guɯ⁵⁵ fṳ³³|mɑ⁵⁵ ʄy²¹
guɯ³³ fu³³|guɯ¹³ fu³³|guɯ¹³ fu³³
||
|ts‘au²¹ lin²¹tsɪ³³|
çi¹³ tsɪ³³|çi¹³ tsɪ³³|çi¹³ tsɪ³³
p‘v̠³³ zɑ³³|kɑ³³ tɕɪ³³|p‘v̠³³ zɑ³³
çɛ²¹ tsɪ̠³³||
zʅ³³ dzɪ⁵⁵|zʅ³³ dzɪ⁵⁵|
za̠³³|py̠²¹za³³|bɣ²¹za³³
zɛ³³|pɣ²¹zᴀ³³|k‘ᴀ⁵⁵zɛ³³
zɛ³³||zɛ³³
zɛr³³|bɣ²¹zɛr³³|zɛr³³bɣ²¹
guɯ⁵⁵fu²¹||''')
