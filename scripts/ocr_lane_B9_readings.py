# coding:utf-8
from pathlib import Path
import csv,json
ROOT=Path(__file__).absolute().parents[1]
pages={372:'''çe²¹ tço³³|t‘ɔ⁵⁵ ts‘i³³ p‘o³³|çe²¹ sᴀ⁵⁵|do⁵⁵ du³³；tɤ̃³³
çe²¹ tço³³|s̠u²¹ tçi²¹|çe²¹ sᴀ⁵⁵|
ɣo³³ ki⁵⁵ xe²¹ tso³³|t‘ɔ⁵⁵ ts‘i³³ p‘o³³|xe²¹ sᴀ⁵⁵|
ʔɪ³³ tçi³³ tçu³³|ɬo³³ ts‘ɪ³³ p‘u³³|çi³⁴ sɑ³³|ʑi³³ pɑ³³
xi¹³ ts̠u⁵⁵|tɔ⁵⁵ ts̠‘i²¹ p‘u⁵⁵|xɔ²¹ ça¹³|tu⁵⁵ pɑ³³
çi³³ tço³³|lɑ²¹ tç‘i⁵⁵ p‘o⁵⁵|ts‘e⁵⁵|nɑ³³ ho³³
ʔə²¹ tçi²¹ z̠a²¹|s̠o²¹ tçi³³|xɯ⁵¹ nio⁵¹|z̠u³³
ɒ⁵⁵ tsi⁵⁵ zɒ²¹|ɬo²¹ ne⁵⁵ si³³ p‘ɒ²¹|xɯ²¹ çe⁵⁵|tɯ³³
ɯ⁴⁴ tçiu⁴⁴|n̩ɪ⁵⁵ nᴀ³³ sɯ³³ dɯ⁴⁴|çɪ²¹ sᴀ⁵⁵|tə̃³³
o⁵⁵ tçi⁵⁵ zo²¹|t‘u²¹ ne³³ si³³ to²²|xɯ²² çe⁵⁵|vu²¹ ʑi⁴⁴
ɪ⁵⁵ ko²²|ɪ⁵⁵ bɯ²¹|ts‘ᴀ²²|mɯ⁵⁵ tɯ⁵⁵
çu³³ tçu³³ zo¹³|piᴀ¹³ çi³³ pɤ³³|xu³³ ts‘ᴀ⁵⁵|
ʔɪ⁵⁵ ts‘a²¹ zɒ⁴⁴|ʔɪ⁵⁵ t‘o²¹ tçe⁵⁵ ɒ⁴⁴|tç‘e²¹ mu⁴⁴|ʑi²² ʑi²¹ tɯ⁴⁴
|k‘i¹³ di⁴⁴ p‘o¹³|mie²¹ dʑo²¹|tɛ³⁴
ŋu³³ tso⁵⁵|t‘ᴀ²¹ n̩i⁵⁵ sɿ³³ do²¹|ts‘ɛ³³ dz̠u³³|ter³³
ʔvu²¹ pɯ²¹ dzɪ⁵⁵||tsɪ²¹ ta⁵⁵|
||tsɪ⁵⁵ tᴀ³³|
vu³³ pi⁵⁵ dzi³³|p‘ɑ²¹ me³³ sɪ³³ ts‘o³³|dze²¹ tɑ³³|ɑ²¹ to⁵⁵ po³³ du³³
çiu⁵⁵ tç‘ɤ³³ du⁵⁵|p‘iɑ²¹ bu²¹ su³³ du⁵⁵|dzi²¹ ta⁵⁵|
pie¹³ tsɪ³³|mau¹³ tçin³³|dʑiɑ²¹ ta⁵⁵|tɛn³³
|ʑi²¹ zɤ⁵³ mæ³³|dzi⁵³ te³³|tɤ⁵⁵
ʔɒ³³ kui²¹|n̩i⁵⁵ ts‘ɪ²¹ p‘a³³|nɛ³³ ta³³|
ɔ³³ sɑ³³|n̩i⁵⁵ ts‘ɪ²¹ p‘a³³|nɛ³³ ta³³|tɤ³³
pu³³ tso⁵⁵|ɬᴀ³³ ne³³ tçi³³ po³³|ts‘a³³|ʑi³³ pe³³
ʔũ³³ tso⁵⁵|t‘ᴀ²¹ sɪ³³ p‘o²¹|ts‘ɛ³³ dz̠u³³|dɤ³³
ʔũ³³ tso⁵⁵|lie²¹ sɿ³³|ts‘ɛ³³ dz̠u³³|tu²¹ pe³³
ʔu³³ tso⁵⁵|t‘ᴀ²¹ n̩i⁵⁵ sɪ³³ do²¹|tser³³|dɤ³³
ʔu²¹ pɯ²¹ tsɪ⁵⁵|səu²¹ tçin³³|tsɪ²¹ ta⁵⁵|tɛŋ³³'''}
def save():
 p=ROOT/'data/ocr/C349_352_visual_readings.tsv'
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for n,s in pages.items():
   rows=s.splitlines();assert len(rows)==28,(n,len(rows))
   for i,line in enumerate(rows,1):
    vals=line.split('|');w.writerow([n,f'{i:02}']+vals+['']*(4-len(vals)))
if __name__=='__main__':save()


pages[373]='''tçi³³|sɪ²¹|sɪ²¹ bᴀ²¹
tçi³³|sɪ²¹|sɪ²¹ se⁵⁵
|sɪ²¹|sɪ²¹ k‘ɒ³³ p‘e⁵⁵
tçi³³|sɪ²¹|sɪ³⁵ k‘ɛ³³ tɭ‘u³³ p‘i⁵⁵
tçi³³|sɪ³³|sɪ³³ k‘ə³³ t‘u³³ p‘i⁵⁵
tçi³³|sɪ³³|sɪ³³ k‘ue³³
kɯ²¹|gɯ³³|gɯ³³ k‘ə²¹
ts̠i⁵⁵ dzi²¹|sɪ³³ qo⁵⁵|sɪ³³ tç‘ɛ³³ be²¹
tç‘ɪ²¹|sei³³|sei³³ k‘ær³³ ts‘u⁴⁴
tçi⁵⁵|sɪ³³|sɪ³³ k‘ᴀ²¹ p‘i⁵⁵
tç‘i²¹|sɪ³³|sɪ³³ k‘ɛ²¹
tçe³³|tçɒ³³|tçɒ³³ mbe⁵⁵
tç‘i²¹|çi³³ kɯ⁵⁵|çi³³ ba²¹ mɒ³³
tç‘i²¹（名）faŋ⁴⁴（动）|si⁵³|si⁵³ kaŋ¹³
ts‘ɪ²¹|sɪ³³|sɪ³³ bie³³
|sɪ³³|sɪ³³ c‘ɤ²¹
|sɪ⁵⁵|sɪ⁵⁵ k‘ɤ²¹
|sɪ³³ ka⁵⁵|sɪ³³ k‘ɛ²¹ be²¹
ts‘ɪ²¹|sɪ³³ tçiɑ²¹|sɪ³³ kuɑ²¹ tçiɑ²¹
tç‘i¹³|sɪ³³|sɪ³³ k‘ue²¹ tsɪ³³
tç‘i³³|sɪ⁵³|sɪ⁵³ ɣæ³³
tsɪ³³|sɪ³³|sɪ²¹ p‘ɪ⁵⁵
tçɪ³³|sɪ³³|sɪ³³ p‘ɪ⁵⁵
|si³³|si³³ p‘a³³
|çi³³|çi³³ bie³³
|çi³³|çi³³ k‘ɛ³³ bie³³
|çi³³|çi³³ bᴀ³³
|sɪ³³|sɪ³³ tç‘ɤ²¹'''
save()
pages[374]='''sɪ²¹ pɤ³³|tç‘i³³|tç‘i³³|k‘u⁵⁵；k‘u⁵⁵ mu²¹
si³³ tsɿ³³|tç‘i³³|tç‘i³³|k‘u⁵⁵ mu²¹
sɪ³³ pɛ³³|tç‘i³³|tç‘i³³|k‘u⁵⁵
si³³ k‘ɯ³³|tç‘i³³|tç‘i³³|xu³³ tç‘i³³
sɪ³³ pə⁵⁵|tç‘i³³|tç‘i³³|k‘u⁵⁵ mu²¹
sɪ³³ pu¹³|tç‘i³³|tç‘i³³|k‘u⁵⁵
gɯ³³ ma⁵⁵|kɯ²¹|k‘ɯ²¹|k‘u²¹ sɒ³³
sɪ³³ q‘ɯ²¹|ts̠i²¹ ni⁵⁵|ts̠‘i²¹|sɪ⁵⁵ q‘o²¹ ɬɒ²¹
sei³³ k‘ə³³|tç‘ɪ³³|tç‘ɪ³³|k‘o²¹ mo²¹
sɪ³³ ts‘ᴀ³³|tç‘i²¹ ni⁵⁵|tç‘i²¹|k‘o²¹ ɬo²²
si³³ k‘ɯ²²|ts̠‘i²¹|ts̠‘i²¹|k‘o²¹ ɬo²²
tçɒ³³ bu²¹|ni¹³ t‘ɛ¹³|t‘ɛ¹³|çe³³ mo²¹ mi¹³
çi³³ kɯ⁵⁵ lɯ¹³|tçi⁵⁵|k‘i⁴⁴ dza²¹ mɒ³³|k‘u⁴⁴ p‘i²¹
si⁵³ moŋ⁴⁴|k‘ɛ⁴⁴|k‘ɛ⁴⁴|ʑe²¹ lo¹³
sɪ³³ tso³³|fer²¹ liᴀ̃⁵⁵|ts‘i³³ mu²¹|xo²¹ t‘o²¹
sɪ³³ c‘e³³|k‘ɯ²¹|k‘ɯ²¹|be⁵⁵ k‘u⁵⁵ ʔn̩²¹ ts‘ɪ³³
sɪ⁵⁵ k‘ɤ¹³|k‘ɯ²¹|k‘ɯ²¹|py⁵⁵ k‘o³³ m̩¹³
si¹³ k‘ə³³|tç‘i²¹|tç‘i²¹|k‘u²¹ xu³³
sɪ³³ py⁵⁵||tç‘ɪ²¹|k‘u²¹ p‘ɑ⁵⁵
sɪ³³ pɯ⁵⁵|tç‘i²¹|tç‘i²¹|xo²¹ xui³³
sɪ⁵³ pɤ⁵³|tç‘i³³|tç‘i³³|k‘ɑ³³ xɑ³³ ts‘ɤ³³
sɪ³³ k‘o²¹|to⁵⁵ sɪ³³|to⁵⁵ sɪ³³|k‘u²¹ ɬa³³
si³³ k‘o²¹|çɪ³³|çɪ³³ ʑi³³|k‘u²¹ ɬa³³
si³³ k‘ɤ³³||ɬi³³|
çi³³ k‘ɤ³³||t‘i³³|
çi³³ tso³³||t‘i³³（ɬi³³）|
çi³³ tso³³||tç‘i³³|
sɪ³³ k‘u³³||k‘ɯ²¹|'''
save()
pages[375]='''k‘u⁵⁵ mu²¹|ɦə²¹ sɯ²¹ pɤ⁵⁵；pɤ⁵⁵ be³³|dʑo²¹ mo²¹
ku³³ mu²¹|ɦə²¹ sɯ²¹ pɤ⁵⁵|dʑo²¹
ŋe⁵⁵|ɦə²¹ sɤ²¹ pe⁵⁵|dʑo²¹
k‘u⁵⁵ tç‘i³³|bu³³ bu³³ be³³ bɛ¹³|dz̠u³³
k‘u⁵⁵ mu²¹|pə²¹ bie³³|dz̠u²¹
k‘u⁵⁵ p‘e⁵⁵|k‘e²¹ ɬy²¹|dʑo²¹
ni²¹ m̩³³ z̠a²¹|go²¹ ka⁵⁵ sɿ⁵¹ pɒ³³|gɒ³³
ni⁵⁵ q‘o²¹ ɬɒ²¹|qi²¹ pɪ²¹ qi²¹ nɒ³³|kɒ³³
k‘o²¹ mo²¹|pɛ⁵⁵ lu²¹|dz̠ɪ²¹ m̩²¹
ni⁵⁵ mu³³ zo²¹|ni²¹ dᴀ³³ no³³ dᴀ³³ no³³|ts̠o²² mᴀ³³
k‘o²¹ ɬo²²|tsᴀ²² tçɪ²²|go²² du²¹
k‘o³³ p‘i³³ mi¹³||dz̠u³³
ʔɒ⁵⁵ ni⁵⁵ tç‘i⁴⁴ mu³³|ʔa³³ po⁵⁵ mɒ⁴⁴|dzɒ²¹ dɯ⁴⁴
lo¹³|pu⁴⁴ tu⁵³|ts̠u⁴⁴ mɔ⁴⁴
xo²¹ t‘o²¹|dzɪ³³ ts̠o²¹ pə²¹|dʑo²¹ mo²¹
k‘u²¹ ts‘ɑ⁵⁵|pø²¹ sɿ²¹|gɑ⁵⁵ mɑ³³
ɛi²¹ ts‘ɪ²¹ m̩¹³||go¹³ mo³³
ni⁵⁵ mɯ³³|pə⁵⁵ ts‘ɿ²¹|dʑo³³ mo³³
nie²¹ my³³|xu²¹ uɑ⁵⁵|du²¹ dʑy⁵⁵
k‘u²¹ p‘ɑ⁵⁵|po²¹ lo³³|dz̠u¹³ kɑ⁵⁵
k‘ɑ²¹ xɑ³³ ts‘ɤ³³|pɤ³³ lɤ⁵⁵ bi²¹|dz̠ɤ³³ mɑ³³
k‘u²¹ ɬa³³|pi⁵⁵ dzɿ³³|ga³³
k‘u²¹ ɬa³³|çɪ³³ ts‘i³⁵ pi⁵⁵ n̩o²¹|ga³³
nie²¹ tç‘i³³|pɤ²¹ lɤ²¹|dzo²¹
k‘o²¹ mu⁵⁵|ʑe³³ tso²¹ sɪ³³ pɤ²¹|dzo²¹ mo²¹
k‘u²¹ mu²¹|ʑi³³ tso²¹ pɤ²¹|dzo²¹
k‘u²¹ mu²¹|tçe³³ tso²¹ sɪ³³ bɤ²¹|dzo²¹ mo²¹
k‘u²¹ ts‘ɿ⁵⁵|py²¹ sɿ²¹|gɑ⁵⁵ ma³³'''
save()
