# coding: utf-8
from pathlib import Path
import csv
p=Path('data/ocr/C269_272_visual_readings.tsv')
block='''çe²¹dzɯ⁵⁵|t‘ᴀ⁵⁵ pu²¹|çe²¹n̥ɣ̱²¹|çe²¹ tɕ‘ə³³
çe²¹dzɯ⁵⁵|t‘ᴀ⁵⁵ bu²¹|çe²¹n̥ɣ̱²¹|çe²¹ tɕ‘ə³³
xɛ̱²¹no³³|||
bɪ³³ dzɪ⁵⁵|lɯ²¹ t‘ɯ³³||bɪ³³ tɕ‘ɛ²¹
xɔ²¹ na³³||xɔ²¹ ŋə̱²¹|xɔ²¹tʂ‘ə²¹
çe²¹ dzɣ⁵⁵|çe²¹dzɣ⁵⁵ti²¹du³³|çe²¹dzu̱³³|çe²¹k‘e²¹
xɯ̱³³ nɛ⁵⁵|lɒ³³ tu̪³³|xɯ⁵¹ nio⁵¹|xɯ⁵¹tçi̱³³li̱³³
xɯ³³ tsi²¹|lɒ²¹ t‘u²¹|xɯ³³n̥i³³tʂi²¹|xɯ³³ tɕ‘ɛ²¹
çæ̱ɾ²¹³dzɪ̱²¹|çæ̱ɾ²¹³ pu̱ɯ²¹|çə²¹ n̥ə̱²¹|çæ̱ɾ²¹³ dzɪ³³
xɯ²² dzi²¹|dᴀ²¹ pu̱³³|xɯ²²no̱³³dzo̱³³|dzi²¹tɕɛ̱³³zo²¹
xɯ²² dzu²¹|dɛ²¹ pu²²|xɯ²² ŋɯ̱³³|xɯ²² tʂo̱²²
xu̪³³ ndzɪ¹³|||xu̪³³ tɕ‘ᴀ³³
xɷ³³ na²¹|de²¹ pɯ⁴⁴|bi̱³³ no³³|xɷ³³ tɕ‘ɪ²¹çi³³ɒ⁴⁴
|da⁵³ŋgu¹³||
tie³³ tsɪ²¹|çe²¹bɛɾ²¹du²¹|çe²¹nə̱³³dzu̱³³|t‘ie̱²¹ sɪ³³
çy⁵⁵ tsɪ⁵⁵|lɑ⁵⁵ n̥⁵⁵ t‘u̱³³||
|||ʑᴀn²¹çin⁵⁵k‘ɯ³³
xə³³ dʑə̱²¹|xə³³ lɑ̱²¹ t‘u̱³³|xə³³ ŋə̱³³|dzɪ²¹ tɕɛ̱³³
||xɯ⁵⁵ ʔi̱³³|xɯ⁵⁵ tʂu̱³³
tin³³ tsɪ³³|tʂ‘ui¹³ tsɪ³³||
ʂɷ³³tse³³||ʂɷ³³dzɣ̱³³|ʂɷ³³hi³³
xo²² dz‘ɪ³³||to⁵⁵ n̥i⁵⁵|xo³³ gu⁴⁴
ʂɣ³³k‘i³³|la³³ t‘u̱³³|ka³⁵ n̥ɛ³³|ʂɣ³³ çi³³
ti̱⁵⁵tsɪ³³|bɛ²¹du²¹|çe²¹n̥ɣ³³dzu²¹|dzɪ̱³³n̥ᴀ²¹
çe²¹nu³³|çe²¹bɛ²¹duɯ²¹|çe²¹nɣ̱³³|çe²¹ts‘ɛ²¹
çie²¹tɕ‘ie⁵⁵|çie²¹bɛ²¹du²¹|çie²¹ŋɣ³³dzu³³|çie²¹tɕ‘ɛ⁵⁵
çe²¹nɣ³³|çe²¹bɛɾ²¹du²¹|çie²¹nɣ³³dzu³³|çe²¹ts‘ɛɾ⁵⁵
ti̱n³³tsɪ³³||xo²¹tɕ‘oŋ²¹|'''
with p.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for r,line in enumerate(block.splitlines(),1):w.writerow([292,r]+line.split('|'))
block='''çe²¹ tʂ‘ɑ̱³³|lu²¹|lu²¹ŋg‘o̱²¹
çe²¹ tʂ‘ᴀ̱³³|lu²¹|lu²¹go̱²¹
xɛ̱²¹lo³³tʂɒ⁵⁵|lu²¹|lu²¹ŋg‘o̱²¹
bɪ²¹ tʂɑ̱³³|lo²¹|lo²¹ŋg‘u²¹
xɔ²¹ tçɑ³³|lɔ²¹|lɔ²¹ŋgu²¹
çe²¹ tʂɑ³³|lu¹³|lu¹³ŋgo²¹
xɯ̱³³tʂɒ³³zɑ̱²¹|lu̪³³|lu̪³³ʔə⁵¹k‘i̱²¹
xɯ³³tɕe²¹mɑ³³|li³³|li³³gɒ³³
çæ̱ɾ²¹³ tʂᴀ³³|lo̱²¹³|lo̱²¹³gu̱²¹
xɯ²² tɕɛ̱³³|lo²²|lo²² po⁵⁵
xɯ²² tçɪ̱³³|lo²²|lo²²go²²
xu̪³³ pi⁵⁵|tsɣ̱̃⁵⁵|
xɷ³³ tsa³³||gɒ³³ mɒ³³
xø¹³ tçɔ⁵³|tʂ‘ɛ²¹|
çe²¹ tɕɛ³³|lo²¹|lo²¹mo²¹lo²¹go²¹
çi⁵⁵ ʂo³³||
||
xə³³tɕɛ̱³³||la³³ gu³³
xɯ⁵⁵ tʂu̱³³po³³||
xɯ⁵⁵ʂuɑ³³|dʑʅ³³guɑ⁵⁵ɣuɑ²¹|dʑʅ³³guɑ⁵⁵k‘a³³k‘ɯ²¹
|dzɑ̱²¹ ɣɷ³³|dzɑ̱⁵³ ka³³mv⁵³
xo³³ʂʅ⁴⁴|lo³³ k‘u⁴⁴|lo³³ g‘ui²¹
ʂɣ³³ ho³⁵|lu̱³³|lu̱³³ ɪ²¹ k‘o³³
çe²¹tɕe³³|lo²¹|lo²¹go²¹
çe²¹tɕɛ̱³³|lo²¹|lo²¹go²¹mo²¹
çie²¹tçie³³|lo²¹|lo²¹tɕ‘ɛ³³go²¹
çe²¹tsᴀ³³|lo²¹|lo²¹tsɛɾ³³lo²¹go²¹
çy⁵⁵so³³||'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([293,r]+line.split('|')+[''])
block='''k‘ᴀ̱³³ gu³³|k‘ᴀ̱²¹ bu²¹|k‘ᴀ̱²¹ ti²¹；k‘ɑ²¹t‘ɔ²¹|k‘ᴀ³³ kuɯ⁵⁵
k‘ᴀ̱²¹|k‘ᴀ̱²¹ bu²¹|k‘ᴀ̱²¹ ti²¹|k‘ᴀ³³ k‘u⁵⁵
k‘ᴀ̱³³ gu³³|k‘ᴀ̱²¹ bɣ²¹|k‘ᴀ̱²¹t‘ɒ²¹|k‘ᴀ̱²¹ kuɯ⁵⁵
k‘ɑ̱³³|k‘ɑ̱³³ k‘ɛ⁵⁵|k‘ɑ̱³³ t‘o²¹|kɑ̱³³ guɯ⁵⁵
k‘a³³ ko⁵⁵|k‘a³³ ga̱¹³|k‘a³³t‘o²¹|k‘a³³ ko⁵⁵
k‘ɑ³³ gu¹³|k‘ɑ³³ ŋu³³|k‘ɑ³³ me³³|k‘ɑ³³ gu¹³ lo⁵⁵
k‘ɑ⁵¹ li̱³³|k‘ɑ⁵¹ k‘ə̱³³|k‘ɑ⁵¹ t‘u³³|k‘ɑ⁵¹ li̱³³ di³³
tɕ‘e³³|tɕ‘e³³ o⁵⁵|tɕ‘e³³ t‘i²¹|tɕ‘e³³ go²¹
k‘ᴀ³³|k‘ᴀ³³bu̱ɯ²¹|k‘ᴀ³³ t‘o̱²¹³|k‘ᴀ³³k‘ɯ⁵⁵
tɕ‘e̱³³|tɕ‘e̱³³ o⁵⁵ dɯ³³|tɕ‘e̱³³ mᴀ³³|tɕ‘e̱³³ ku³³
tç‘ɪ̱²²|tç‘ɪ̱²² vu⁵⁵|tç‘ɪ̱²² mɛ⁵⁵|tç‘ɪ̱²² k‘o²¹
lu̪³³ kᴀ⁵⁵|lu̪³³ ʔɣ³³|lu̪³³ tɒ²¹|lu̪³³
xɯ⁵⁵|xɯ⁵⁵ dɪ³³|xɯ⁵⁵ t‘ɯ³³|xɯ⁵⁵ lɪ³³
loŋ¹³|loŋ³⁴ ŋɔ¹³|loŋ¹³ ke¹³|loŋ¹³ tʂu¹³
tɕ‘e³³|tɕ‘e³³ ŋu³³ kə³³|tɕ‘e³³ mɛɾ³³|tɕ‘e³³ kᴀ⁵⁵
c‘a³³|c‘a³³ dy⁵⁵|c‘a³³ ti³³|c‘a³³ ku⁵⁵
k‘ɛ⁵⁵ ku̪²¹|k‘ɛ⁵⁵ mo³³|k‘ɛ⁵⁵ mɛ¹³|k‘ɛ⁵⁵ ku̪³³
ts‘ɑ³³ tɕ‘e³³|tɕ‘e³³ vu⁵⁵ t‘e²¹|tɕ‘e³³ mɛ⁵⁵|tɕ‘e³³ kɑ³³
ts‘ɑ⁵⁵ k‘uᴀ³³|ts‘ɑ⁵⁵k‘uᴀ³³p‘ɑ⁵⁵ts‘ɪ²¹|ts‘ɑ⁵⁵k‘uᴀ³³dᴀ⁵⁵ɣo²¹|ts‘ɑ⁵⁵k‘uᴀ³³kɑ⁵⁵lɑ⁵⁵
ts‘ɑ⁵⁵ k‘uɑ³³|ts‘ɑ⁵⁵k‘uɑ³³p‘ɑ⁵⁵tɕ‘i²¹|ts‘ɑ⁵⁵k‘uɑ³³tɕ‘i⁵⁵k‘u³³|ts‘ɑ⁵⁵k‘uɑ³³le⁵⁵
k‘æ³³ u⁵⁵|k‘æ³³ dʑʅ²¹ le³³|k‘æ³³ dzɪ²¹|k‘æ³³ u⁵⁵
k‘uɛ³³ gu³³|k‘uɛ³³ gu³³ li⁴⁴ bu⁴⁴|k‘uɛ³³ gu³³ dzɪ²¹ tço²¹|k‘uɛ³³ gu³³ ko³³
zɪ̱³⁴ k‘ɛ³³|zɪ̱⁵⁵ k‘ɛ³³ li³³ bu³⁵|zɪ̱⁵⁵ dzɪ³⁵|zɪ̱⁵⁵ k‘ɛ³³ k‘u³³ tɕ‘o³⁵
tɕ‘e³³|tɕ‘e³³ʔu³³dɣ³³|tɕ‘e³³ma³³|tɕ‘e³³kᴀ⁵⁵
tɕ‘e³³tso²¹|tɕ‘e³³ʔũ³³|tɕ‘e³³mɛ³³|tɕ‘e³³kᴀ⁵⁵
tɕ‘ie³³|tɕ‘ie³³ʔũ³³|tɕ‘ie³³mɛ³³|tʑ‘ie³³kᴀ⁵⁵
k‘ᴀ³³|k‘ᴀ³³ʔũ³³|k‘ᴀ³³mɛɾ³³|k‘ᴀ³³k‘o²¹
k‘ɑ³³|k‘ɑ³³ʔu²¹dy⁵⁵|k‘ɑ³³ti̱²¹mi⁵⁵|k‘ɑ³³ku⁵⁵'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([294,r]+line.split('|'))
block='''k‘ᴀ³³ndz‘e³³|k‘ᴀ̱³³ n̥e̱⁵⁵|ʑe³³ bɣ³³
k‘ᴀ̱³³dze³³|k‘ᴀ̱³³ n̥e̱⁵⁵|lɣ⁵⁵ bɣ²¹
k‘ᴀ²¹ndz‘e̱²¹||li̱⁵⁵ bɛ²¹
k‘ɑ̱³³ ndz‘ɪ³³|k‘ɑ̱³³ nɪ̱²¹|lu̱³³ bɣ²¹
k‘a³³ bu³³|k‘a³³ lie̱²¹ŋie̱¹³|lo̱¹³bo²¹
k‘ɑ³³ gu¹³ de¹³|k‘ɑ³³ gu¹³ŋgo²¹|ɣo⁵⁵ tɕ‘e⁵⁵
k‘a⁵¹ dzɪ̱³³ bɑ²¹|k‘a⁵¹ k‘i̱²¹|ṃ²¹ bə³³
tɕ‘e³³ tsɪ²¹|tɕ‘e³³ ni⁵⁵|ŋɒ⁵⁵ pɯ²¹
k‘ᴀ³³ dzei⁴⁴|k‘ᴀ³³ nɨ⁵⁵|lo⁵⁵ bə̱²¹³
tɕ‘e̱³³ tsi²²|tɕ‘e̱³³ ni²¹|lu̱²¹ po²²
tç‘ɪ̱²² dzɪ²²|tç‘ɪ̱²² ɪ⁵⁵ dzɪ̱²²|lu̱²¹ bɯ²²
lu̪²² dᴀ̱²¹|lu̪²² ndzo¹³|tɕ‘u⁵⁵ bu̪²¹
xɯ⁵⁵ dzɒ³⁵|xɯ⁵⁵ gɷ³³ di²¹|lɯ⁴⁴ bɯ²¹
loŋ¹³|loŋ¹³ gɔ²¹|fe⁵³
tɕ‘e³³ n̥e̱²¹ pi³³|tɕ‘e³³ n̥e̱²¹|lu̱²¹ bə²¹
c‘a³³ dzɪ⁵⁵|c‘a³³ c‘e²¹|m̩²¹ be⁵⁵
k‘ɛ⁵⁵ bo³³||m̩⁵⁵ bɛ³³
tɕ‘e³³ dzə̱³³ xə²¹|tɕ‘e³³ tɕ‘i²¹|lɯ̱²¹ bɛ̱³³
ts‘ɑ⁵⁵ k‘uᴀ³³ mu²¹ xɯ²¹||ʔɪ²¹ dzo³³
ts‘u⁵⁵ k‘ua³³ ʔu²¹ pi⁵⁵||li²¹ dzo³³
k‘æ³³ dɑ²¹ dɑ²¹||lɣ⁵³
k‘uɛ³³ gu³³ dz‘a⁵⁵|k‘uɛ³³ gu³³ k‘ui³³|ti²¹ bo³³
zɪ̱⁵⁵ k‘ɛ³³ dza⁵⁵|zɪ̱⁵⁵ k‘ɛ³³ mo³⁵|ti²¹ bo³³
tɕ‘e³³dʑe⁵⁵|tɕe³³mo²¹|lu̱²¹bɣ²¹
tɕ‘e³³dʑe⁵⁵|tɕe³³nie²¹|tɣ²¹bɣ²¹
tɕ‘ie³³dʑe⁵⁵|tçie³³nɛ̱²¹|lu̱²¹bɣ²¹
k‘ᴀ³³tɕe⁵⁵|kᴀ³³nie̱²¹|lu̱²¹bɣ²¹
k‘ɑ³³dʑɣ⁵⁵na²¹|k‘ɑ³³ṃ²¹pɯ²¹|mo²¹pɛ⁵⁵'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([295,r]+line.split('|')+[''])
