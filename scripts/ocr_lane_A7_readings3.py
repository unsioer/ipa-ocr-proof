# coding: utf-8
from pathlib import Path
import csv
p=Path('data/ocr/C281_284_visual_readings.tsv')
block='''mb‘e³³ɣᴀ⁵⁵ zɪ³³；pɔ³³tu⁵⁵|dzɯ̱⁵⁵ mo²¹|tᴀ̱²¹ nɔ³³|mb‘e³³ lᴀ̱⁵⁵
ʂᴀ̱⁵⁵ te̱⁵⁵|tsi̱⁵⁵ mo²¹|ʔᴀ⁵⁵ tə²¹|be³³ lᴀ̱⁵⁵
ᴀ⁵⁵ ɦ‘o̱²¹||dzu̱⁵⁵ nu̱³³|mb‘e³³ lᴀ̱⁵⁵
tuɯ̱²¹ tɯ̱³³||tu⁵⁵ tu̱²¹|tʅ‘u²¹ lɑ̱²¹
tə⁵⁵ tə²¹|dzɯ̱¹³ dzu̱²¹|t‘ə²¹|la̱¹³ də²¹
p‘o²¹ ts‘o⁵⁵|xe²¹ mo²¹||mbu³³ lɑ¹³
pə³³ xə̱³³||ʂə̱³³ mu̪³³ du̪³³|le⁵⁵ tʂʅ⁵⁵ pu̱ɯ²¹
p‘ɛ³³ du²¹||dzo̱²¹ ni⁵⁵|ɬu²¹ lɛ³³ tu²¹
bei³³ tə³³|ʂᴀ⁵⁵ mæɾ³³|ᴀ⁵⁵tu⁵⁵ tu³³|bei³³ lᴀ⁵⁵
kᴀ³³ bi²¹ᴀ³³po̱³³|tsi⁴⁴ mo³³|t‘ɛ³³ bɛ³³|lɛ̱²¹ dɯ²¹
ᴀ³³tɯ³³|çɪ⁵⁵ k‘ᴀ̱⁵⁵|ɬo²² k‘o²²|lɪ̱²¹ dɯ²¹
bu⁵⁵ bᴀ²¹|bɛ¹³ dzu̱³³|gu²¹ ʑɒ¹³|lo⁵⁵ dy⁵⁵
be²¹ to³³|k‘ɯ²¹ dzɪ⁴⁴||k‘ɯ²¹ la⁴⁴
p‘iɑŋ¹³ bu⁴⁴|||p‘iɑŋ¹³ tu⁴⁴
ᴀ⁵⁵ t‘ᴀ²¹ tə̱³³|dʑʅ²¹ du³³||liɛ̱²¹ du̱²¹
p‘ɑ⁵⁵ tu⁵⁵ tu³³||ʔma⁵⁵ k‘ɑ⁵⁵|p‘ɑ⁵⁵ lɪ̱²¹
tu⁵⁵ tu²¹||mɛ⁵⁵ ko¹³|p‘ᴀ³³ lei⁵⁵
dɑ³³ lə̱³³|tsɪ̱⁵⁵ dzo²¹|p‘a̱³³ ts‘o³³ do³³|le̱²¹ dɯ̱²¹
tɑ⁵⁵ li⁵⁵||ʂo³³ hyu³³|p‘iɑ⁵⁵lᴀ̱²¹
ko³³ pi⁵⁵||ui²¹ tçiŋ²¹ te⁵⁵|p‘iɑ⁵⁵ la²¹
pɪ⁵³ no³³|tʂ‘i³³ k‘ɣ⁵³|gɣ³³ tɑ³³|tʂ‘ʅ³³ k‘ɣ⁵³ p‘ɑ²¹
dʑo⁵⁵ bi⁵⁵|||ʔi³³ t‘u³³ li⁵⁵
dʑo⁵⁵ bi²¹|gu⁵⁵ tɕ‘i²¹||lo⁵⁵ k‘ɣ³³
ɬᴀ²¹p‘e²¹|ɬᴀ²¹dʑʅ²¹|ɬᴀ²¹pe⁵⁵ts‘o²¹|lɛ̱²¹dɯ̱²¹
ᴀ⁵⁵tɣ³³|dzɯ̱²¹du̱³³|uei²¹ʑᴀ³³|lie̱²¹dɯ̱²¹
ᴀ⁵⁵t‘ᴀ²¹tɣ³³|dʑʅ²¹do³³|ᴀ³³pe⁵⁵ts‘o²¹|lie̱²¹du̱²¹
ᴀ⁵⁵t‘ɒ²¹tɣ³³|tsɪ̱²¹dzo²¹|vie²¹ʑɒ³³|lᴀ̱²¹tɣ̱²¹
tɛ²¹lɛ²¹py³³||zɪn³³pu⁵⁵|p‘a⁵⁵li̱²¹'''
with p.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for r,line in enumerate(block.splitlines(),1):w.writerow([304,r]+line.split('|'))
block='''gɣ²¹|ɬo⁵⁵|ɬo⁵⁵ tɕ‘u³³
se³³ dʑe̱³³|ɬo̱⁵⁵|ɬo̱⁵⁵ tɕ‘u³³
çe³³ gɛ³³|ɬo⁵⁵|ɬo⁵⁵ tʂ‘u³³
çɪ³³ dzɪ̱³³|ɬo̱²¹|ɬo̱²¹tɕ‘o³³
ŋg‘u²¹ tɕe⁵⁵|ɬɔ̱¹³ bie³³|ɬɔ̱¹³ k‘ɔ³³
|ɬu⁵⁵|ɬu⁵⁵ tɕ‘u³³
fi⁵⁵ dzɪ̱³³|la̱²¹|la²¹ k‘u̪²¹
tçʅ³³ bɛ³³|ɬɒ⁵⁵|ɬɒ⁵⁵ ku²¹
sei³³ dzɪ⁴⁴|ɬo⁵⁵|ɬo⁵⁵ k‘o²¹
tçi²² bi²¹|lo⁵⁵ bi²¹ 或 vi²¹ ni̱⁵⁵|ko⁵⁵ k‘o²²
çɪ³³ dzɪ̱²²|lo⁵⁵ bɛ²²|lo⁵⁵ k‘o²²
dɣ⁵⁵ pᴀ¹³|lo³⁴|lo³³ tɕ‘u¹³
gɷ²¹ pɪ³⁵|lɒ⁵⁵ bi⁴⁴|lɒ⁵⁵ k‘ɷ³³
zoŋ¹³so¹³ zɪ̱¹³|lɔ⁴⁴|lɔ⁴⁴ k‘oŋ⁴⁴
çe⁵⁵ dʑe⁵⁵|ɬo̱²¹|
ʔy⁵⁵ by⁵⁵|ʔlɑ²¹|ʔlɑ²¹ c‘e²¹
go¹³ by³³|lo¹³|lo¹³ k‘ɯ⁵⁵ p‘ei⁵⁵
dzɪ̱³³ bə³³|mɑ³³ lu⁵⁵|lu⁵⁵ k‘u³³
|lu²¹ ts‘ɪ²¹|lu²¹ tɕ‘i²¹
so³³ zɪ̱³³|gu̪²¹ lu̪⁵⁵|k‘u̪⁵⁵ ʑau³³
zɪ̱²¹ bɣ³³|tʂ‘ʅ³³ n̥i²¹|tʂ‘ʅ³³ n̥i³³ k‘ɣ³³
tso³³ p‘i²¹ ʂɪ³³ go³³|ɬa⁵⁵|ɬa⁵⁵ ku⁴⁴ zɣ³³
ʂo³³ bo³³|ɬa⁵⁵|ɬa⁵⁵ n̥i³³ bo³³
dzɪ̱⁵⁵ɬᴀ²¹|ɬo̱²¹|ɬo̱²¹ts‘o³³
çe⁵⁵dzɪ̱⁵⁵|ɬo̱²¹|ɬo̱²¹ts‘o³³
çi⁵⁵dei⁵⁵|ɬo̱²¹|ɬo̱²¹ts‘o³³
çie⁵⁵tɕe⁵⁵|ɬo̱²¹|ɬo̱²¹ts‘o³³
çi⁵⁵ɒ⁵⁵|la²¹|lɑ²¹k‘u̪⁵⁵tɕ‘o̱²¹'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([305,r]+line.split('|')+[''])
block='''ɬo⁵⁵ t‘ɔ²¹|ɬo⁵⁵tɕ‘i̱⁵⁵p‘ᴀ³³|ɬo⁵⁵ guɯ³³|ɬo⁵⁵ dɯ³³
ɬo̱⁵⁵ t‘ᴀ²¹|ɬo̱⁵⁵ tɕ‘i⁵⁵ p‘ᴀ⁵⁵|ɬo̱⁵⁵ gu²¹|ɬo̱⁵⁵ dɯ³³
ɬo⁵⁵ t‘ɒ²¹|ɬo⁵⁵ tɕ‘i³³|ɬo⁵⁵|
ɬo̱²¹ to²¹|ɬo̱²¹ tɕ‘i²¹ pa̱³³||
ɬɔ̱¹³ t‘o²¹|ɬɔ̱¹³ tɕ‘i²¹|ɬɔ⁵⁵|ɬɔ̱¹³ ŋə³³
ɬu⁵⁵ t‘o⁵⁵|ɬu⁵⁵tɕ‘i¹³|ɬu⁵⁵|ɬo⁵⁵dy³³
la̱²¹ t‘u³³|la̱²¹ k‘ɯ³³ puɯ⁵⁵|la̱²¹|la̱²¹ du̪²¹ zɑ̱²¹
ɬɒ⁵⁵ t‘o̱³³|ɬɒ⁵⁵ tʂ‘i³³|ɬɒ⁵⁵ çɛ²¹|ɬɒ⁵⁵ zɒ²¹
ɬo⁵⁵ t‘o̱²¹|ɬo⁵⁵ tɕ‘ɪ̱²¹pᴀ³³|ɬo⁵⁵|ɬo⁵⁵n̥ə³³dɯ³³
lo⁵⁵ t‘u⁴⁴|lo⁵⁵ tɕ‘i²² bɛ³³|lo⁵⁵bi²¹ 或 vi²¹ ni⁵⁵|lo⁵⁵bi²¹nuɯ⁵⁵t‘ɛ²¹zo²¹
lo⁵⁵ t‘ɯ⁴⁴|lo⁵⁵ gu̱ɯ²¹|lo⁵⁵ bɛ²²|lo⁵⁵pᴀ³³ tsi³³ zo²¹
lo⁵⁵ t‘ɒ¹³|lo⁵⁵ tɕ‘e³³|lo³³ xᴀ̱³³|lo³³ n̥ᴀ̱³³
lɒ⁵⁵ t‘ɯ³³|lɒ⁵⁵ tɕ‘i²¹ puɯ⁵⁵|lɒ⁵⁵ bi⁴⁴|lɒ⁵⁵ bi⁴⁴tçi⁵⁵ li⁵⁵ɒ⁴⁴
lɔ⁴⁴ taŋ¹³|lɔ⁴⁴ k‘ei¹³|lɔ⁴⁴ maŋ¹³|lɔ⁴⁴ do⁵³
ɬo̱²¹ t‘ᴀ²¹|ɬo̱²¹ts‘ɪ²¹|ɬo̱²¹|ɬo̱²¹ bɛɾ⁵⁵ du³³
ʔlɑ²¹ t‘u³³|ʔlɑ²¹ k‘ɯ⁵⁵ p‘ɪ³³|ʔlɑ²¹|ʔlɑ²¹ t‘y³³
lo¹³ t‘ᴀ¹³|lo¹³ kuɯ⁵⁵ pei⁵⁵||lo¹³ tɯ³³ k‘u⁵⁵
lu⁵⁵ t‘ɑ³³|lu⁵⁵ tɕ‘e²¹|lu⁵⁵ bo²¹|mɑ³³lu⁵⁵tɪ⁵⁵ŋɯ⁵⁵zo²¹
lu²¹ dɑ⁵⁵|||xᴀŋ⁵⁵ k‘u̪⁵⁵
k‘u̪⁵⁵ tan³³|k‘u̪⁵⁵ tço³⁴||ts‘eŋ⁵⁵ k‘u̪⁵⁵
tʂ‘ɪ³³ n̥i²¹dɔ²¹|tʂ‘ɪ³³ n̥i³³ le³³|tʂ‘ɪ³³ n̥i³³tɕ‘i³³ tʂɪ⁵⁵|
ɬa⁵⁵ ka³³|ɬa⁵⁵ sɪ³³|ɬa⁵⁵ ko⁴⁴ po³³|ɬa⁵⁵ dzɪ³³
ɬa⁵⁵ ka³³|ɬa⁵⁵ çɪ³³|ɬa⁵⁵ kɣ²¹po³³|ɬa⁵⁵ dzɪ³³
ɬo̱²¹t‘ᴀ²¹|ɬo̱²¹tɕ‘i²¹|ɬo̱²¹guɯ²¹|ɬo̱²¹tsu³³zo³³
ɬo̱²¹t‘ᴀ²¹|ɬo̱²¹tɕ‘i²¹|ɬo̱²¹|ɬo̱²¹bɛ̱²¹dɯ³³
ɬo̱²¹t‘ᴀ²¹|ɬo̱²¹gɣ²¹|ɬo̱²¹|ɬo²¹nɣ³³zo³³
ɬo̱²¹t‘ᴀ²¹|ɬo̱²¹tɕ‘i²¹|ɬo̱²¹|ɬo̱²¹bɛɾ²¹dzu³³
lo²¹t‘u³³|lɑ²¹k‘ɯ⁵⁵pi̱³³||lɑ²¹t‘y³³'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([306,r]+line.split('|'))
block='''ɬo⁵⁵ tɕ‘u³³ tʂᴀ̱²¹|ᴀ⁵⁵ ndz‘i²¹；dzo̱⁵⁵vɣ̱³³|tɕ‘e̱⁵⁵ ne̱³³
dzu̱³³ tʂᴀ̱²¹|çe²¹|tɕ‘i⁵⁵ nɣ̱³³
ɬo⁵⁵ tʂᴀ̱²¹|dzu̱⁵⁵ və³³|tɕ‘e̱³³ ne̱²¹
ɬo̱²¹ pu⁵⁵ tʂɑ̱³³||p‘u²¹ tɕ‘i̱²¹ nɣ³³
ɬɔ¹³ tça³³|tɕ‘in²¹ tsɯ³³|tɕ‘i²¹ nə³³
ɬu⁵⁵ tʂo⁵⁵|dʑe̱²¹ ve³³|tɕ‘i⁵⁵ n̥i³³
la̱²¹ k‘u̪²¹ tʂɒ³³||ʂa̱²¹ k‘e⁵¹ ne⁵¹
ɬɒ⁵⁵ dzo̱²¹ ui⁵⁵|ɬɒ⁵⁵ ʑɛ²¹|tʂĩ²¹ nuɯ³³
ɬo⁵⁵ dzu̱⁵⁵ tʂᴀ³³|t‘æ̱ɾ²¹³|tɕ‘ɪ̱²¹ nə³³
dzo̱²¹ pi²²|xɯ²² t‘ɛ²²|tɕ‘e̱³³ no̱³³
dzu̱²¹ çi³³|tɕ‘ɪ̱²¹ tsi²²|tɕ‘i³³ nu̱ɯ³³
lo²² pi⁵⁵||p‘o̱³³ tɕ‘e̱³³ nu¹³
dzo⁴⁴ çi³³|xɯ³³ bi⁴⁴|k‘e²¹ mo²¹
lɔ⁴⁴ pi⁴⁴|zo̱ŋ⁵³|p‘ɔ⁴⁴ k‘e¹³ to⁵³
dzu̱²¹ n̥i̱²¹ tɕe³³||ts‘ɪ⁵⁵ nə³³
ʔlɑ²¹ k‘u̪⁵⁵ pɑ²¹ tʂɑ³³||k‘ɯ⁵⁵ nɪ̱³³
lo¹³ t‘i¹³ pe³³ tʂo³³||k‘ɯ⁵⁵ ni³³
lu⁵⁵ çɛ⁵⁵ ti̱³³||tɕ‘i⁵⁵ nə̱³³
dzo̱²¹ ʂu⁵⁵|xɯ³³ ts‘ɪ²¹|mɑ⁵⁵ ts‘ɪ⁵⁵ ny³³
ku̪⁵⁵ tɛ⁵⁵ so³³||tɕ‘i⁵⁵ nə³³
tʂ‘ɪ³³ n̥i³³ hæ³³||mæ³³ ts‘ɣ³³ ny³³
dʑo⁵⁵ va³³|b‘o³³ ɬa⁵⁵|sɪ⁴⁴ nie³³
ɬa⁵⁵ tçi²¹|bo³³|çɪ̱³⁵ n̥ɛ³³
||so⁵⁵p‘e̱²¹tçi⁵⁵nɣ³³
||tɕ‘i⁵⁵nɣ̱³³
||tɕ‘i⁵⁵nɣ³³
||tɕ‘i⁵⁵nɣ³³
||k‘ɯɪ⁵⁵mi̱³³'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([307,r]+line.split('|')+[''])
