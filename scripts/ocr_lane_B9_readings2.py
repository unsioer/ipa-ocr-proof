# coding:utf-8
from pathlib import Path
import csv
R=Path(__file__).absolute().parents[1];pages={380:'''t‘ɔ²¹ ʑi³³ dʑi³³ bo³⁵|t‘u³³ bo³³|p‘u²¹ ŋɔ²¹|ɦə²¹ mɔ³³ ko³³ gu²¹
dʑi³³ bo³⁴|t‘u³³ bo³³|mi³³ bɤ³³|ɦə²¹ bə²¹
dʑi³³ bɒ³³|t‘u³³ dʑi³³ bɒ³³|mi³³ tso³³|ɦə²¹ ko³³
tɭ‘u³³ ʑɪ³³ dʑi³³|t‘u³³||
gie³³|tɯ²¹|tç‘i⁵⁵ dʑie²¹|mi⁵⁵ ʑi²¹
t‘o²¹ ʑi³³ t‘u²¹ ts‘i³³|t‘u¹³|pu²¹ ŋo³³|
gɯ²¹ bə³³|su³³ bə³³|mi³³ k‘a⁵⁵|mi³³ k‘a⁵⁵
z̠i²¹ mɑ³³|ɬu²¹ dz̠i²¹ tɬe³³|mɪ³³ k‘ɒ²¹|hɛ²¹ k‘ɒ³³
z̠ɪ²¹³ t‘u²¹ z̠ɪ³³|t‘ɯ²¹ z̠ɪ²¹ m̩²¹|mɪ⁴⁴ bə⁴⁴|zə³³ dɯ³³ no⁵⁵ n̩ɪ³³
ʑi²¹ mo²² t‘u²¹ ʑi²¹|t‘o²² ʑi²¹ mo²²|dʑi²¹ ɣo²¹|tçᴀ³³ tᴀ⁵⁵
t‘u²¹ z̠ɪ²¹ ʑi²² mo²²|ɬo²² ʑi²² mo²²|mɪ³³ bɯ²²|tçᴀ²² si²²
dʑe¹³ t‘ɛ²¹|çi³³ dʑe¹³|me³³ ʑe³³|
dʑi⁴⁴ ka³³|ʔɒ⁵⁵ k‘u²¹|ɣo⁴⁴ k‘o⁴⁴|nɯ⁴⁴ ni⁴⁴
|||maŋ³⁵
dzɪ³³ mo²¹|t‘u²¹|mi⁵⁵ ts‘o³³|tçiᴀ³³ tᴀ⁵⁵
dʑi²¹ p‘i²¹|tu³⁵ lɑ²¹ bɯ⁵⁵|dʑi²¹ p‘i²¹ ɣɯ⁵⁵ mɑ⁵⁵|hi⁵⁵ ʔlu³³
|||
t‘ɑ²¹ ʑi²¹ dʑi²¹ p‘i²¹|p‘u³³ dʑi²¹ p‘i²¹|mi³³ di²¹ k‘u²¹ tɑ⁵⁵|tçɛ³³ tçe⁵⁵
t‘ɑ²¹ zʔ²¹ xɯ⁵⁵ piɑ³³|dz̠u²¹||
dʑi²¹ p‘i²¹||mi⁵⁵ na³³|hi⁵⁵ k‘u³³ t‘əu¹³ lu⁵⁵
|||dzɑ²¹
t‘ɤ²¹ zɪ³³ ts‘i²¹|xuɑ³³ ts‘i²¹|p‘u²¹ n̩o³³ dzɤ³³|dzɤ³³ gu³³ pu³³ lu³³
t‘u²¹ ts‘i³³|ka³³ ʑo²¹|bo²¹ lu³³|dz̠u³³ gu³³ pu³³ lu³³
ɬu²¹||mi⁵⁵ ts‘o³³|dʑe³³ ɣo³³
p‘ᴀ⁵⁵ tsɪ²¹||mi⁵⁵ ts‘o³³|dʑe³³ ɣo³³
dʑi³³ ʑo³³||dʑie³³ dʑo²¹|dʑe³³ dʑo²¹
||mi⁵⁵ ts‘o³³|tçe³³ ɣo³³
p‘iɑu⁵⁵ tsɪ³³|||'''}
def save():
 with (R/'data/ocr/C357_360_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for n,s in pages.items():
   lines=s.splitlines();assert len(lines)==28,(n,len(lines))
   for i,l in enumerate(lines,1):
    vals=l.split('|');w.writerow([n,f'{i:02}']+vals+['']*(4-len(vals)))
save()
pages[381]='''p‘u³³|ndʑ‘e²¹|ts‘e³³；dzɔ³³ bɤ³³
p‘u³³|dʑe²¹|
p‘ɤ³³|n̩dʑ‘e²¹|
p‘u³³|ndʑ‘ɪ⁵⁵|
p‘ɯ³³|ndʑ‘ie²¹|bə²¹
p‘i⁵⁵|ndʑi²¹|
fu²¹||nu³³ z̠a⁵⁵
p‘u²¹|tçɪ²¹|li⁵⁵
ᴀ²¹ p‘ɯ²²|dzær²¹³|ᴀ²¹ zɪ³³ bɯ²¹
i³³ p‘u²¹|tçi²² ɣo²¹|i³³ zo²¹
vu²² p‘u²¹|dzɪ²²|nɯ³³ zo²¹
ᴀ³³ p‘ɤ¹³|dzu⁵⁵|li¹³ çi²¹
ʔɒ³³ p‘u⁴⁴|dʑi²¹ dza²¹|
i⁴⁴ p‘o⁴⁴||
p‘u³³|dʑe²¹ ɣo²¹ ts‘ᴀ³³|dʑe²¹ ɣo²¹ mer³³
fi²¹|ts̠aŋ⁵⁵ vi³³|by³⁵ zɑ²¹
ts‘ɪ²¹||
p‘ɯ²¹|dzɪ³³ bɯ³³|bə³³
p‘u²¹|xɯ⁵⁵ piɑ³³ bu³³|
p‘u²¹|so²¹|li⁵⁵ çi¹³
pɪ⁵³ p‘u³³||
p‘u³³ t‘a³³|dʑ‘ɤ³³|
p‘u³³ tçi⁵⁵|ndz̠ɤ³³|li⁵⁵ ts‘i³³
ɣᴀ²¹ p‘u³³|tsᴀ⁵⁵ ɣo²¹|li⁵⁵ zo³³
p‘u³³|dʑie²¹ ɣo²¹|li⁵⁵ mɛ³³
p‘u³³|tçe²¹ ɣo²¹|li⁵⁵ mɛ³³
p‘u³³|ts̠aŋ⁵⁵|tçe²¹ ɣo²¹ mer²¹
fi²¹||çi²¹'''
save()
pages[382]='''ɣo³³ p‘u³³|ɣo³³ p‘u³³|t‘ɔ²¹ ʑe³³|so³³ so⁵⁵ mo²¹
ɣo³³ p‘u³³|ɣo³³ p‘u³³|t‘ɔ²¹ hi³³|so³³ so⁵⁵ mo²¹
ɣo³³ p‘ɤ³³|ɣo³³ p‘ɤ³³|t‘ɒ²¹ ʑe³³|su³⁵
ɣu³³ p‘u³³|ɣu³³ p‘u³³|tɭ‘u³³ ʑi³³|sɪ³³
ɣu³³ p‘ɯ³³|ɣu³³ p‘ɯ³³|t‘ɯ²¹ ɦi³³|sɯ³³
ɣu³³ p‘i³³|ɣu³³ p‘i³³|t‘o²¹ ʑi³³|su³³ nɑ³³
ʔa²¹ fu²¹|ʔa²¹ fu²¹|t‘o²¹ z̠a²¹|sɿ²¹
dz̠i²¹ ɣɒ²¹|ɣɒ²¹ p‘u²¹|t‘o²¹ z̠ɪ²¹|sɪ⁵⁵
vu³³ p‘ɯ³³|vu³³ p‘ɯ³³|tu²¹ z̠ɪ³³|sɪ⁴⁴ su²¹
ɣo²¹ p‘u²¹|ɣo²¹ p‘u²¹|t‘u²¹ ʑi²¹|so⁵⁵
ɣo²¹ p‘u²¹|mo²² p‘u²¹|t‘u²¹ zɪ²¹|sɔ⁵⁵ so²¹ n̩ɪ³³
ɣo¹³ p‘ɤ¹³|lo⁵⁵ p‘ɤ¹³|t‘ɒ⁴⁴ ʑe³³|çi¹³ so⁵⁵ mo³³
ɣɒ²¹ ɒ⁴⁴ p‘u⁴⁴|ɣɒ²¹ ɒ⁴⁴ p‘u⁴⁴|t‘ɒ⁴⁴ ni⁴⁴ ke⁵⁵ ɒ⁴⁴|sɪ³⁵ sɒ³³ mɒ²¹ mi⁵⁵
||ts̠u⁴⁴ ʑe¹³|ts̠u⁴⁴ ʑe²¹ mɔ¹³
ɣo³³ p‘u³³|ɣo³³ p‘u³³|t‘ᴀ²¹ ʑi³³|su³³ so²¹
ɣɑ²¹ fi²¹|ɣɑ²¹ fi²¹|t‘i²¹ wu²¹|t‘i²¹ wu²¹ tsɪ⁵⁵
ɣo²¹ ts‘ɪ²¹|ɣo²¹ ts‘ɪ²¹|t‘ᴀ²¹ ɣɯ³³|t‘ᴀ²¹ ɣɯ³³ tsɪ⁵⁵
vu²¹ ku⁵⁵ p‘ɯ²¹|vu²¹ ku⁵⁵ p‘ɯ²¹|t‘ɑ²¹ ʑi²¹|su⁵⁵ dzɪ²¹
||t‘ɑ²¹ zɪ²¹|t‘ɑ²¹ zɪ²¹
koŋ³³ tsɪ²¹||t‘ɛ²¹ zə²¹|t‘ɛ²¹ zu²¹
kɷ³³ tsɪ⁵³|ɣɑ⁵³ p‘v³³|t‘o⁵⁵ ʑi²¹|væ⁵³
ɣɤ³³ p‘u³³|ɣɤ³³ p‘u³³|t‘ɤ²¹ z̠ɪ³³|bɒ³³ ma³³
ɣɯ³³ p‘u³³|ɣɯ³³ p‘u³³|t‘ɤ²¹ ʑi³³|bu³³ ma³³
ɣo³³ p‘u³³||t‘ᴀ²¹ ʑe³³|
ɣo³³ p‘u³³||t‘ᴀ²¹ ʑi³³|
ɣo³³ p‘u³³||t‘ᴀ²¹ ʑe³³|
ɣo³³ p‘u³³||t‘ɒ²¹ ʑi³³|
||t‘i²¹ ɣu²¹|'''
save()
pages[383]='''so³³ so⁵⁵|ndʑ‘ɔ²¹ ndʑ‘u²¹|li²¹ du³³；so²¹ tɯ³³ gu²¹ dzɛ²¹
so³³ so⁵⁵|dzᴀ²¹ dz̠u²¹|ku²¹ li²¹
su³³|tsɒ⁵⁵ ndz‘u²¹|ndz‘u²¹ mᴀ⁵⁵
sɪ³³ p‘ɛ³³|ɬɑ³³ gɑ⁵⁵ mi⁵⁵ çi²¹|li²¹ dʑi³³
sɯ³³ t‘o²¹||ʔa²¹ ɣɯ²¹
su³³ p‘e³³|sɑ³³ ts‘ɑ⁵⁵|ɑ²¹ ɣɤ⁵⁵ hie³⁴
sɿ²¹ pɯ²¹|ts‘ɒ³³|do²¹ k‘u²¹
sɪ⁵⁵ pɯ²¹|mɪ²¹ sɪ²¹|çɛ⁵⁵ dzɪ²¹
sɪ⁴⁴ su²¹|bə²¹³ ko³³|ku²¹³ sɪ²¹³
so⁵⁵ po²²|nɔ⁵⁵ dzɪ²¹|so⁵⁵ dʑi³³
so⁵⁵ so²¹|sᴀ⁵⁵ mɪ²¹ ᴀ³³ lɯ²¹ li⁵⁵|no⁵⁵ dzɪ²¹
çi¹³ so⁵⁵|lɤ²¹ mɛ³³|
sɪ³⁵ sɒ³³||
ts̠u⁴⁴ ʑe³⁵|lɔ³⁵|
su³³|ᴀ⁵⁵ lo²¹ ts‘er²¹|ᴀ²¹ ɣɯ²¹ n̩ie⁵⁵ dʑe⁵⁵
t‘i²¹ wu²¹ 或 peŋ²¹|ɣɑ³³ c‘ɤ⁵⁵ k‘u²¹|
t‘ᴀ²¹ ɣɯ³³ peŋ³³|xei⁵⁵ go³³|
su⁵⁵|ɑ⁵⁵ ɣo²¹|du²¹ di²¹
t‘ɑ²¹ zɪ²¹||ɣu⁵⁵ zɪ⁵⁵
t‘ɛ²¹ pɯ²¹|xe²¹ gu³³|pə³³ xuɑ⁵⁵
t‘o⁵⁵ ʑi²¹||
t‘ɤ²¹ zɪ³³|z̠a⁵⁵ ho⁴⁴|lo³³ pɪ⁴⁴
t‘ɤ²¹ ʑi³³|z̠a⁵⁵ ho²¹|bu³³ dɤ³³
sɿ³³|ᴀ³³ li⁵⁵ tçᴀ²¹|ᴀ²¹ ɣu²¹ ne⁵⁵ dʑɛ⁵⁵ so²¹
su³³ so²¹|ᴀ⁵⁵ li⁵⁵ ts‘ᴀ²¹|ᴀ²¹ ɣɤ²¹ nie⁵⁵
su³³ sɒ²¹|ᴀ⁵⁵ li⁵⁵ tsɛ²¹|ᴀ⁵⁵ ɣɯ²¹ n̩e⁵⁵ dʑe⁵⁵
su³³|ᴀ⁵⁵ sɤ²¹|ᴀ²¹ ɣɤ²¹ n̩i⁵⁵ dʑe⁵⁵
t‘i²¹ ɣu²¹ pen²¹|xa²¹ pa²¹|'''
save()
