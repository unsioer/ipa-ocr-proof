# coding: utf-8
from pathlib import Path
import csv
p=Path('data/ocr/C289_292_visual_readings.tsv')
block='''ʔo³³ ŋg‘ɣ³³ du³³|p‘o³³ kᴀ̱²¹|so⁵⁵lo³³p‘o²¹|ɣᴀ̱⁵⁵ p‘o²¹
ʔu³³ gɣ³³|p‘o²¹kᴀ̱²¹|p‘o²¹|mu²¹t‘e³³p‘o²¹
ɣo³³ ŋg‘ɛ³³|p‘o²¹kᴀ̱²¹|p‘o²¹|ɣᴀ̱⁵⁵ p‘o²¹
ʔɯ³³ŋg‘ɯ³³dɯ³³|p‘u²¹dzɪ⁵⁵|su²¹lu²¹p‘u²¹|mu²¹ p‘u²¹
ʔɯ³³ ŋgɯ̱³³|p‘u²¹dzi⁵⁵|p‘u²¹|mu²¹ p‘u²¹
ŋa³³ ŋgɣ³³|mi³³ mi¹³ ka³³|so⁵⁵lo³³ p‘o³³|mu²¹ p‘o²¹
ʔə̱²¹dɯ³³gu̱ɯ²¹|vi⁵¹lio⁵¹ ʂa̱²¹|ʂa²¹|xə̱³³dzo̱⁵⁵ʂa̱²¹
o⁵⁵ qo²¹ dzi²¹|p‘ɒ²¹dʑɛ²¹qo²¹mɑ³³|sɒ³³ lɒ³³p‘ɒ²¹|tsi⁵⁵ p‘ɒ²¹
zɪ³³go̱²¹ gu̱ɯ²¹ dɯ̱²¹|p‘u̱²¹³ gᴀ⁵⁵|p‘u̱²¹³|tsei³³ p‘u⁴⁴
o⁵⁵ guɯ²¹|p‘o²²ᴀ³³ dʑɛ̱²¹zo²¹|su³³lo²²p‘o²²|tsi⁵⁵ p‘o²²
ɪ⁵⁵ guɯ²¹|p‘o̱²²lᴀ⁵⁵dzɪ²¹|p‘o²²|tsi⁵⁵p‘o²²
ʔi̱³³ gu¹³|p‘o̱³³ndʑe⁵⁵|p‘o³³|mɣ̱²¹p‘o³³
ʔɪ̱⁵⁵ gɷ¹³|p‘ɒ²¹ ga⁴⁴la⁴⁴|sɒ³³ lɒ³³ p‘ɒ²¹|mɯ³³ p‘ɒ²¹
mɔ¹³ gui⁴⁴|p‘ɔ¹³ pɔ¹³||
ŋu³³ gə²¹||ʂo⁵⁵lo⁵⁵p‘ie²¹|mᴀ̱²¹ pu⁵⁵
ʔvu̪²¹ ca²¹ du̪⁵⁵|ʔmɛ⁵⁵ bo³³|ʔmɛ⁵⁵|dzɪ²¹ ʔmɛ⁵⁵
m̩²¹ kᴀ⁵⁵ du̪³³|mɛ⁵⁵ bu⁵⁵|so¹³ lo³³ mɛ⁵⁵|dzi²¹ mɛ⁵⁵
vu⁵⁵ gə²¹ du³³|mɛ³³ bɔ³³|p‘o²¹ mɛ³³|dzi²¹ mɛ³³
|mɑ⁵⁵ bo³³|çi²¹ mɑ⁵⁵|ᴀ⁵⁵ lo³³ mɑ⁵⁵
tʂeŋ¹³t‘əu¹³|mɑ⁵⁵xua³³ la³³|mian²¹ pu̱⁵⁵|dzɪ²¹ za³³ mɑ⁵⁵
ŋ̩³³ gɣ⁵³|mæ³³ p‘ɑ³³ b‘ɷ⁵⁵|mæ³³|dzɣ⁵³ mæ³³
ʔɒ³³ k‘u²¹ tɕ‘o⁵⁵|mu³³ si³³a⁴⁴bɒ³³|mu³³ si³³ dzɪ̱²¹|mu²¹ p‘ɑ³³
o³³ k‘u²¹|m̥u³³si³³a³⁵bu̱³³|m̥u³³ sɪ³³|m̥u²¹ p‘ɑ³³
ʔu³³gɣ²¹||so⁵⁵p‘e̱²¹|
ʔu³³gɣ²¹||so⁵⁵lo⁵⁵pie²¹|
ʔu³³gɣ²¹||so⁵⁵p‘e²¹|
ʔu³³gɣ²¹||so⁵⁵lo⁵⁵p‘ᴀ²¹|
zʅ²¹kɑ²¹du̪⁵⁵||mɛ⁵⁵|dzi²¹mɛ⁵⁵'''
with p.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for r,line in enumerate(block.splitlines(),1):w.writerow([312,r]+line.split('|'))
block='''nə̱⁵⁵ p‘o²¹|nə̱⁵⁵ p‘o²¹ dzɪ̱⁵⁵|gɯ²¹po̱²¹；po̱²¹
nə̱⁵⁵ p‘o²¹|p‘o²¹dᴀ̱²¹|pu̱²¹
nə̱⁵⁵ p‘o²¹|p‘o²¹ be³³|pu̱²¹
ɬo³³ p‘u³³|p‘ɯ²¹ bɪ³³|pu̱³³
ɬo³³ p‘u⁵⁵|p‘u²¹ be²¹|po³³
|p‘o²¹ bu³³|pie³³
nə⁵⁵kɒ³³ʂa̱²¹|ʂa̱²¹ tʂ‘ɪ²¹ be²¹|po⁵¹
pɯ³³ tʂ‘ɒ⁵⁵|p‘ɒ³³ pɪ⁵⁵ mɑ³³|po̱³³
p‘u̱²¹³ dzɪ⁵⁵|p‘u̱²¹³ p‘æɾ⁵⁵|
lo⁵⁵ p‘o²² lu⁵⁵ bɛ³³|lo⁵⁵ p‘o²² bɛ³³|bu²¹ ts‘ɛ̱²²
nᴀ̱²¹ p‘o²²|p‘o²² bɛ²²|pu³³ 或 ʂi⁵⁵ xo³³
tᴀ̱³³|p‘o̱³³ dʑe̱⁵⁵|
k‘ɯ²¹ ne⁴⁴ p‘ɒ²¹|p‘ɒ²¹ xa³³ la³³ a⁴⁴|bu⁴⁴ p‘ɒ²¹
||
p‘o²¹ dzɪ̱²¹ lie²¹|p‘o²¹ tʂ‘ɪ²¹ bie²¹|
pɑ⁵⁵tsɪ²¹ʔnɑ²¹ʔme⁵⁵|ʔmɛ⁵⁵ts‘ɪ²¹ k‘ɯ²¹|ɣɯ⁵⁵ pu³³
|mɛ⁵⁵ k‘u̪¹³|
nɑ̱²¹ tʂ‘o³³|mɛ³³ lo³³ bɪ²¹|zɪ̱³³ po̱³³
py³³ mɑ⁵⁵|mɑ⁵⁵ xᴀ²¹|
pɯ³³ tʂ‘u⁵⁵|mɑ⁵⁵ ha²¹|tʂ‘əu¹³ tsɪ³³
|mæ³³ tʂ‘ʅ³³|
do⁵⁵ p‘a³³|do⁵⁵ p‘a³³ bi³³|ʂu²¹ mo²¹
du⁵⁵ p‘a³³|p‘a³³ ts‘ɪ³³|tɕɛ³³ tʂʅ³³
||
||
||
||
||'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([313,r]+line.split('|')+[''])
block='''po̱²¹|dzo²¹；dzo²¹mo²¹|dzo³³ k‘o³³|dzo³³ k‘o³³t‘u³³；tʂ‘e²¹t‘u³³
pa̱²¹|dzo²¹|dzo³³ k‘o³³|tʂ‘ɣ²¹t‘u³³
pu̱²¹|dzo²¹|tɕ‘e̱²¹ t‘u³³|tɕ‘e̱²¹ t‘u³³
|dzu³³ zɪ̱²¹|tɕ‘ɪ³³ t‘ʅ²¹|tɕ‘ɪ³³ t‘ʅ²¹
po³³|dzu³³ dɯ⁵⁵|tɕ‘ie²¹ t‘ɯ²¹|tɕ‘ie²¹t‘ɯ⁵⁵t‘ɯ²¹
pie³³|dzo²¹|dzo²¹ t‘u¹³|dzo²¹ t‘u³⁴ t‘u³⁴
po⁵¹|dzɒ³³ kɒ³³|tɕ‘i³³ ʂu̪³³|tɕ‘i³³ ʂu̪³³
po³³|tsɒ²¹ si̱²¹|tɕ‘i²¹ ɬu̱²¹|tɕ‘i²¹ ɬu̱²¹ mɑ³³
pu³³|dzu̱²¹³|ᴀ̱²¹ t‘ɯ²¹³|ᴀ̱²¹ t‘ɯ²¹³t‘ɯ²¹³tʂᴀ³³
pu³³|i³³sᴀ²¹ 或 dzo²¹k‘o²²|tʂ‘o³³t‘o²² 或 tso²²bi³³|tʂ‘o³³t‘o²²ᴀ³³t‘o²²mo³³
pu̱³³|dzo²²|dzo²² tçɪ̱⁵⁵|dzo²²tçɪ̱⁵⁵ɬo²²bɯ²¹
|tɕ‘u³³ mu³³|ts‘e³³ p‘i³³|ts‘e³³ ndɣ⁵⁵
po³³|tsɒ³³ mɒ³³|tɕ‘i²¹ ku³³|tɕ‘i²¹ k‘u²¹mɒ³³
p‘ɔ¹³ bia⁵³|zɔ¹³|k‘ɔ¹³|k‘ɔ¹³ piu¹³
|dzo̱²¹|tɕ‘e²¹ t‘u⁵⁵|tɕ‘e²¹ t‘u⁵⁵
ɣɯ⁵⁵ pu⁵³|hɑ⁵⁵ se²¹|dzɑ²¹ k‘ɑ⁵⁵|dzɑ²¹k‘ɑ²¹fu̪⁵⁵
|p‘ᴀ¹³ tɕ‘i²¹|dzo²¹ k‘o¹³|dzo²¹ ko¹³ fei⁵⁵
zɪ̱³³ po³³|lo̱⁵⁵ mo̱²¹|k‘o³³|k‘o³³ p‘u³³
|dzu⁵⁵|tʂ‘u⁵⁵ p‘u̪⁵⁵|tʂ‘u⁵⁵p‘u̪⁵⁵p‘u̪⁵⁵
tuaŋ⁵⁵ tsɪ³³|tʂ‘o³³ lo³³|dzu⁵⁵ k‘u⁵⁵|dzu⁵⁵k‘u⁵⁵p‘ɑ³³p‘u̪⁵⁵
|dzɑ²¹|tʂ‘ɪ³³|tʂ‘ʅ³³ ts‘ɣ³³
tɕɛ³³ tʂʅ³³|dza³³|tʂ‘ɣ³³|tʂ‘ɣ³³ t‘u³³
tɕɛ³³ ɬo²¹|dza³³ ma³³|tʂ‘ɣ³³|tʂ‘ɣ³³ tɕ‘u³³
|||
|||
|||
|||
|||'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([314,r]+line.split('|'))
block='''dzo³³ k‘o³³ ne²¹|tʂ‘e²¹ n̥ɔ³³|dzo³³ k‘o³³ mu²¹；tʂ‘e²¹mu²¹
tʂ‘ɣ²¹ ne²¹|tʂ‘ɣ²¹ n̥ᴀ³³|tʂ‘ɣ²¹ mu²¹
|tɕ‘e̱²¹ n̥ɒ³³|tɕ‘e̱²¹mɣ²¹
tɕ‘i³³ tʅ‘i²¹ ṇ²¹|tɕ‘ɪ³³ n̥ɔ³³|tɕ‘ɪ tʅ‘i²¹ mu²¹
tɕ‘ie²¹ ni⁵⁵ ni²¹|tɕ‘ie²¹ nu³³|tɕ‘ie²¹ mɯ²¹
dzo²¹ t‘u¹³ nɣ²¹|dzo²¹t‘u¹³n̥o³³|dzo²¹t‘u¹³mi²¹
tɕ‘i³³ ni̱³³|tɕ‘i³³ niɔ⁵⁵|tɕ‘i³³ ṃ³³
tɕ‘i²¹m³³mo²¹mɑ³³|tçi²¹ nɔ⁵⁵ mɑ³³|tçi²¹ k‘ɯ²¹
ᴀ̱²¹t‘ɯ²¹³nɨ²²tçɪ²²|tçæ̱ɾ²¹³ n̥ə³³|ᴀ̱²¹t‘ɯ²¹ muɯ²¹
tʂ‘o³³ t‘o²²ni³³guɯ²¹mo²²|tso²² ni²¹|tso³³ bi³³ i³³ mu̱³³
dzo²²tçɪ̱⁵⁵nɨ³³bɪ³³|dzo²²tçɪ̱⁵⁵vu²²ŋɯ²¹|dzo²² tçɪ̱⁵⁵mu²²
ts‘e̱³³ ndɣ⁵⁵|ts‘e̱³³n̥ɒ¹³p‘i³³|
tɕ‘i²¹ nuɯ³³mɒ³³|tɕ‘i²¹ ni⁵⁵|tɕ‘i²¹ dzɪ¹³
k‘ɔ³⁴ni¹³|kɔ¹³n̥aŋ²¹|
tɕ‘e²¹ nə⁵⁵|tɕ‘e²¹ nᴀ³³|tɕ‘e²¹ mu²¹
dza²¹k‘ɑ⁵⁵ʔṇ⁵⁵|tɕ‘i⁵⁵ nu̪²¹|
dzo²¹ k‘o¹³ ʔɪ³³|tçi¹³ nᴀ²¹|dzo¹³ k‘o³³ m̩²¹
k‘o³³ ni̱³³|tɕ‘ɪ³³ nɑ²¹|tɕ‘ɪ³³ mɯ³³
tʂ‘u⁵⁵ p‘u⁵⁵ ʔi̱⁵⁵|tʂ‘u⁵⁵ ʔia²¹|tʂ‘u⁵⁵p‘u̪⁵⁵my³³
dzu⁵⁵k‘u⁵⁵p‘ɑ³³ʔni⁵⁵|tʂ‘ɯ⁵⁵ n̥iɑ²¹|dzu⁵⁵k‘u²¹ mu̱³³
tʂ‘ʅ³³ nɣ³³|tʂ‘ʅ³³ n̥i³³|tʂ‘ʌ³³mv̱⁵³
tʂ‘ɣ³³ ni³³|tʂ‘ɣ⁴⁴ n̥o³³|tʂ‘ɣ⁴⁴ mo²¹
tʂ‘ɣ³³ n̥i³⁵|tʂ‘ɣ³⁵ n̥o³³|tʂ‘ɣ³³ mo³⁵
||
||
||
||
||'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([315,r]+line.split('|')+[''])
