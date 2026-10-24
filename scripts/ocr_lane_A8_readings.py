# coding: utf-8
import csv
from pathlib import Path
pages={320:'''ʔᴀ³³ nᴀ̱⁵⁵|ʔᴀ⁵⁵ le̱²¹ tsᴀ̱⁵⁵|ts‘o̱²¹；ts‘o̱²¹bɑ̱³³|ʑo³³ ʑi³³
ʔᴀ⁵⁵ nᴀ̱⁵⁵|ʔᴀ⁵⁵ lɣ⁵⁵ tsᴀ̱⁵⁵|ts‘o̱²¹|ʑo³³ ʑi³³
ᴀ²¹ bə̱³³|tɕe̱²¹ mi³³ le²¹tsᴀ̱⁵⁵|ts‘ɒ²¹|ʑʏ³³ ʑʏ³³
bɛ̱²¹ bɛ̱²¹||tsɛ²¹|ʑi¹³ ʑi³³
bə²¹ bə²¹|t‘an³³ ʑie²¹|mie²¹|mie²¹
pɑ³³ pɑ³³||ts‘e²¹ bɑ³³|ts‘e⁵⁵ʑɣ²¹
ʔa²¹ ʔu̱³³|tɕ‘i̱³³ ṃ³³ t‘ə³³|tʂ‘ə³³|ʑʅ³³
tsɒ³³ pɒ³³|q‘o²¹ ɕɪ²¹ mɑ³³|ts‘i³³|ʑo̱²¹ ʑi²¹
pᴀo⁴⁴ pᴀo⁴⁴|tɕ‘æ̱r²¹³ ṃ²¹|tɕ‘æ̱r²¹³|ʑɪ⁴⁴ ʑɪ⁴⁴
go²¹ dʑe̱²¹|ts‘u²¹ mu̱³³ tɕe̱⁵⁵ le̱⁵⁵|tsᴀ²²|vu²¹ zi²²
pᴀ³³ pᴀ³³|gu̱²¹ s̱i̱²¹|ts‘ɛ²²|ʑu̱²¹ ʑi̱²²
pᴀ̱³³ pᴀ̱³³|pᴀ̱²¹ mᴀ̱²¹ ʔᴀ̱⁵⁵|ʔᴀ̱⁵⁵dze¹³tɕ‘i̱³³|ɣɒ¹³sɣ³³ tɕ‘i̱³³
tɕ‘e²¹ na⁴⁴|tɕ‘i²¹ ni³³bi³³ lɪ³³|ʔɒ³³ tɕ‘i²¹|ʔɒ³³ tɕ‘i²¹
mu⁴⁴ pie⁵³|mu⁴⁴ loŋ¹³|si¹³|ʑu⁴⁴
ᴀ⁵⁵ tɛ̱²¹|tɕ‘e̱²¹ mu²¹ tɕe̱²¹|tʂ‘er²¹|ʑo³³ ʑi²¹
hɑ⁵⁵ pu³³|hɑ⁵⁵ dʑi²¹|ts‘ɛ¹³|ʑu⁵⁵ ɣu⁵⁵
go²¹ pᴀ³³|xo¹³ ly¹³ tɕi⁵⁵|ts‘ɛ³³|y⁵⁵ ɣu⁵⁵
go²¹ ŋə⁵⁵|go²¹ luu⁵⁵|ts‘uɑ⁵⁵|ʑɑ³³ ʑi³³
ɑ⁵⁵ piɑ³³||tʂ‘ɑ⁵⁵|ʑu⁵⁵ zɪ⁵⁵
ɑ⁵⁵ piɑ³³|ts‘ɪ⁵⁵ ʑi³³|ts‘æ³³|ʑy⁵⁵ ʑy⁵⁵
kɑ³³ le³³|gɑ²¹ t‘ɣ⁵⁵ lɣ⁵³|ts‘ɪ³³|ʑʅ²¹
bɑ⁴⁴ ba³³|t‘a²² lɛ²² dz‘ɪ³³|ts‘ɪ³³|ʑo²¹ zɪ³³
fu³³||ts‘ɪ³³|ʑo²¹ zɪ³³
||mɛ⁵⁵|mɛ⁵⁵
||ts‘ɛ²¹|ʑo³³ʑi²¹
||ts‘ɛ²¹|ʑo³³ʑi²¹
||ts‘ɛr²¹|ʑo³³ʑi²¹
||ts‘ɛ⁵⁵|ʑu⁵⁵ɣu⁵⁵'''}
# More page readings appended after their independent enlarged-sheet inspection.
def save():
 with Path('data/ocr/C297_300_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for p,text in pages.items():
   rows=text.splitlines();assert len(rows)==28,(p,len(rows))
   for i,row in enumerate(rows,1):
    v=row.split('|');w.writerow([p,f'{i:02}']+v+['']*(4-len(v)))
if __name__=='__main__':save()
pages[321]='''vᴀ̱⁵⁵ ts‘o̱²¹|ɣɔ⁵⁵ tʂe³³|ts‘o³³
vᴀ̱⁵⁵ ts‘o̱²¹|vᴀ⁵⁵ tʂe³³|ts‘o³³
vᴀ̱⁵⁵ ts‘ɒ²¹|ɣɒ⁵⁵ tɕe̱³³|ts‘o³³
vɑ̱²¹ ts‘ɛ³³|ɣo⁵⁵ tɕɪ³³|ts‘u³³
va̱¹³ mie²¹|ɣo⁵⁵ tɕe̱⁵⁵|ts‘u³³
vɑ¹³ ts‘e¹³|ɣo⁵⁵ tʂi̱¹³|ts‘u³³
ve⁵⁵ tʂ‘ə³³|ʔo̱²¹ tɕ‘i̱³³|tʂ‘a̱²¹
ve²¹ ts‘æ³³|ɣo²¹ dʑi⁵⁵|ts‘ɒ²¹
vᴀ⁵⁵ ts‘æ̱r²¹³|o̱²¹ tɕə⁴⁴|ts‘u³³
ve̱²¹ ts‘ᴀ²²|vu²¹ tɕi³³|ts‘o²¹
vɪ̱²¹ ts‘ɛ²²|ɣʉ²¹ tɕɪ³³|ts‘o²¹
vo⁵⁵ tɕ‘i̱³³|ɣɒ¹³ tse̱³³ po⁵⁵|ts‘o³⁴
va⁴⁴ tɕ‘i²¹|ɣɯ⁴⁴ tɕi³³|ts‘ɒ⁴⁴ mu³³
vɔ⁴⁴ si¹³|ɣɑŋ²¹ tɕa¹³|sɔ⁴⁴
vie̱²¹ tʂ‘er²¹|ɣᴀ²¹ tɕe̱⁵⁵|tʂ‘o³³
ɑ⁵⁵vɪ̱²¹ ts‘e⁵⁵|wu²¹ tɕi⁵⁵|ts‘a²¹ bo³³
ᴀ³³ vei⁵⁵ ts‘ɛ³³|ɣᴀ²¹ tɕi¹³|tʂ‘ᴀ²¹ bu⁵⁵
ve̱²¹ ts‘ɛ³³|vɑ²¹ tɕɪ³³|ts‘o²¹ k‘a̱²¹
ʑoe²¹ tsuɑ⁵⁵||ts‘o²¹ bo³³
va²¹ tʂ‘ɑ⁵⁵|ʑɑ²¹ tʂɯ⁵⁵|ts‘u²¹
ve¹³ ts‘æ³³|ɣo³³ tʂʅ³³|tʂ‘ɑ³³
vi⁵⁵ sɪ³³|ɣo²¹ tɕi³³|ts‘ɣ³³
vo⁵⁵ ts‘ɪ³³|vo²¹ tɕi³³|ts‘ɣ³³
||
||
||
||
||'''
save()
pages[322]='''xo³³|n̥i³³ xo³³|vᴀ̱⁵⁵ xo³³|xo³³ ts‘u³³
xo³³|n̥i³³ xo³³|vᴀ̱⁵⁵ xo³³|xo³³ ts‘u³³
xo³³|n̥ʏ³³ xo³³|vᴀ̱⁵⁵ xo³³|ndʑ‘ɒ̱²¹
xu³³|n̥³³ xu³³|vɑ̱²¹ xu³³|xu³³ mb‘u³³
xu³³|ŋi³³ xu³³|va̱¹³ xu³³|xu³³ t‘u⁵⁵
xu³³ bɑ³³|n̥y³³ xu³³|vɑ¹³ xu³³|xu³⁴ t‘u¹³
xa̱²¹|ʔə̱³³ n̥⁵⁵ xa̱²¹|ve⁵⁵ xa⁵⁵|xa̱²¹ s̱u̱³³ mɯ⁵⁵
xɒ²¹|ŋu²¹ xɒ²¹|ve²¹ xɒ²¹|xɒ²¹ ts‘i³³mɑ³³
xu³³|n̥ɪ³³ xu³³|vᴀ⁵⁵xu³³|xu³³ ts‘u̱²¹³
xo²¹|ni²¹ xo²¹|ve̱²¹ xo²¹|i³³ ts‘ᴀ²² mo³³
xo²¹ mɛ⁵⁵ mɛ̱²¹|mu²¹ xo²¹|vɪ̱²¹ xo²¹|mɛ⁵⁵ mɛ̱²¹ ts‘ɛ²²
xo³³|ni¹³ xo³³|vo⁵⁵ xo³³|xo³³ tɕ‘i̱³³
ʔɒ³³ xɒ⁵⁵|ni⁴⁴ xɒ⁵⁵|va⁴⁴ xɒ⁵⁵|ʔɒ³³ tɕ‘i²¹ ba²¹ a⁴⁴
ʔu⁵³|niu²¹ ʔu⁵³|vɔ⁴⁴ ʔu⁵³|ʔu⁵³ su¹³
xo³³|n̥i³³ xo³³|vie̱²¹ xo³³|tʂ‘u⁵⁵ xo³³
xɑ²¹|ɑ⁵⁵ ṇ²¹xɑ²¹|ɑ⁵⁵ vɪ̱²¹ xɑ²¹|xɑ²¹ ts‘ɪ⁵⁵
xo²¹|ᴀ³³ ni²¹ xo²¹|ᴀ³³vei⁵⁵ xo²¹|xo²¹ ts‘ɪ¹³
xo²¹ da̱³³|ŋɯ²¹ xo²¹ da³³|ve̱²¹ xo²¹ da³³|xo²¹ p‘u³³
xu²¹|ɑ⁵⁵ n̥i²¹ xu²¹|ʑœ²¹ xu²¹|ts‘uɑ⁵⁵ pyu³³
xu²¹|ɑ⁵⁵ n̥u²¹ xu²¹|va²¹ xu²¹|xu²¹ sa²¹
xɑ³³|ni³³ xɑ³³|ve³³ xɑ³³|xɑ³³ xe⁵⁵
xɣ³³|lɣ³³ xɣ³³|vi⁵⁵ xɣ³³|xɣ²¹ su³³
s̱ɣ³³|lɣ³³ s̱ɣ³³|vo⁵⁵ s̱ɣ³³|ts‘u³⁵ s̱ɣ³⁵
xo³³|n̥ɣ³³xo³³|ve²¹xo³³|ne⁵⁵xo³³ts‘u²¹
xo³³|n̥i³³lɛ³³xc³³|vie²¹xo³³|bo⁵⁵ɣo³³tsa²¹
xo³³|n̥i³³xo³³|ve̱²¹xo³³|ts‘ɛ²¹xo³³
xo³³|n̥i³³xo³³|vᴀ̱²¹xo³³|bɒ⁵⁵xo³³ts‘u⁵⁵
xɑ²¹|ɑ⁵⁵ṇ²¹xɑ²¹|a⁵⁵vi²¹xɑ²¹|xɒ²¹ts‘u⁵⁵'''
save()
pages[323]='''xo³³ s̱e⁵⁵|xo³³ tʂ‘ʅ⁵⁵|xɔ̱²¹ bɔ̱²¹
xo³³ s̱e⁵⁵|xo³³ tʂ‘ʅ⁵⁵|xo̱²¹ bɔ̱²¹
nə̱⁵⁵|xo³³ tɕ‘ʏ⁵⁵|xo̱²¹ bɒ̱²¹
xu²¹ dʑu²¹|xu³³ bɪ³³ nɪ³³|xu²¹ dʑu²¹ fɛ̱²¹
xu³³ ni⁵⁵ ni²¹|xu³³ bie³³ nie⁵⁵|xu³³ dʑɯ²¹
xu³³ s̱y⁵⁵|xu³³ bɑ³³ bi⁵⁵ n̥e¹³|xu³³ bu³³ fe²¹
xa̱²¹ ni³³ tʂʅ⁵⁵|xa̱²¹ tʂ‘ʅ²¹|zə²¹ gu̱³³
xɒ²¹ bɛ³³|xɒ²¹bɯ²¹nɪ³³mɑ³³|xɒ²¹ bɛ³³ zɒ²¹
xu³³ ɕə⁴⁴|xu³³ tʂ‘ʅ²¹|ᴀ̱²¹ nᴀ⁵⁵
i³³ ni³³ zo²¹|i³³ xo²¹ tʂ‘i²¹ bi²¹|i³³ ni³³ zo²¹
xo²¹ ɕɪ³³|xo²¹ tʂ‘u²¹|mɛ⁵⁵ mɛ̱²¹ kᴀ²² pᴀ²²
xo³³ ɕe̱⁵⁵|xo³³ts‘ɛ¹³nu̱²¹|xo³³ nᴀ¹³
ʔɒ³³ xɒ⁵⁵ na⁴⁴|ʔɒ³³ xɒ⁵⁵ts‘u⁴⁴mɒ³³|xa⁵⁵ ts‘o²¹
ʔu⁵³ kui¹³|ʔu⁵³ n̥⁵³i¹³|ʔu⁵³ tʂ‘u⁵³
kə̱³³ xo³³|tʂ‘ɪ²¹ xo³³|kᴀ³³ pᴀ³³ xo³³
χɑ²¹ nɪ̱²¹|χɑ²¹ tʂ‘ʅ²¹|xɑ²¹ gu̱³³ bɪ̱⁵³
χ²¹ nei⁵⁵|χo²¹ tʂ‘i³³by²¹ny²¹|
xo²¹ ni̱³³|xo²¹ tʂ‘ʅ²¹ ni³³|xo²¹ dʑu³³ kə³³
xu²¹ nᴀ²¹ tʂʅ⁵⁵|xu²¹tʂ‘ʅ⁵⁵ny⁵⁵|xu²¹ kᴀŋ³³ pᴀ³³
xu²¹ de³³|xu²¹ be²¹ nɯ⁵⁵|xu²¹kan³³pa³³
xɑ⁵³ dzɑ²¹|xɑ³³ tʂ‘ɷ³³nɣ⁵⁵|xɑ³³ hæ³³
xɣ²¹ sɪ³³|xɣ³³ dz‘ɪ³³ ni³³|xɣ³³ gu²¹
dɣ³⁵ s̱ɣ³³|s̱ɣ³³ bo²¹ ni³³|s̱ɣ³³ gu²¹
||
||
||
||
||'''
save()
