# coding: utf-8
import csv
from pathlib import Path
pages={328:'''k‘o̱³³|k‘o̱³³ mu²¹|k‘o̱³³ sᴀ̱²¹|no̱²¹ k‘o̱³³
k‘o̱³³|ɕi⁵⁵ k‘o̱³³|ts‘u⁵⁵ k‘o̱³³|nu̱³³ k‘o̱³³
k‘ɒ³³|k‘ɒ³³nu̱⁵⁵|k‘ɒ³³sᴀ̱²¹|ᴀ⁵⁵nu̱²¹ k‘ɒ³³
k‘ɛ³³|k‘ɛ³³ndʑ‘ɛ³³|k‘ɛ³³sɑ̱³³|ʔɑ³³nu³³k‘ɛ³³
va̱¹³ k‘ə̱³³|va̱¹³ k‘ə̱³³si̱²¹|ts‘u³³ k‘ə³³|no³³ k‘ə̱³³
k‘e³³|k‘e³³ ts‘e¹³|k‘e³³ tɕy¹³|n̥e³³ k‘e³³
ve⁵⁵ dʑɒ³³|ve⁵⁵ dʑɒ³³mɯ⁵¹|ve⁵⁵ dʑɒ³³s̱e⁵¹|no⁵¹ k‘ə̱²¹
tɕ‘ɛ²¹|tɕ‘ɪ³³tɕ‘ɛ²¹|tɕ‘ɛ²¹no³³mɑ³³|ᴀ³³no³³tɕ‘ɛ²¹
k‘ær³³|k‘ær³³ dzei⁴⁴|k‘ær³³ sᴀ³³|ᴀ⁴⁴nu³³k‘ær³³
i³³ k‘ᴀ²¹|i³³ k‘ᴀ²¹nu³³zo²¹|i³³ k‘ᴀ²¹kɯ⁵⁵tᴀ̱³³mo³³|ᴀ³³nu̱³³ k‘ᴀ²¹
vu²² k‘ɛ²¹|k‘ɛ²¹s̱i⁵⁵|k‘ɛ²¹ sɪ²²|ᴀ³³nu²²k‘ɛ²¹
ts‘e̱³³ tɕ‘i¹³|ts‘e̱³³ tɕ‘i¹³mi¹³|ts‘e̱³³ tɕ‘i¹³mɒ¹³|nu̱⁵⁵ tɕ‘i¹³
k‘i⁴⁴|tɕ‘i²¹ k‘i⁴⁴mu³³|tɕ‘i²¹ k‘i⁴⁴dɷ⁴⁴mɒ³³|ʔɒ³³dʑɪ²¹ɒ⁴⁴
po⁵³|i̱²² ʔdɛ¹³|i̱⁴⁴ tø⁵³|nu⁴⁴ po⁵³
tɕ‘e²¹ k‘er³³|tɕ‘e²¹k‘er³³mu²¹|tɕ‘e²¹k‘er³³pie³³|nu̱³³s̱er³³pie³³
p‘e²¹|p‘e²¹nu̱³³|p‘e²¹ ɕɪ̱³³|ɑ⁵⁵ no³³ p‘e²¹
xo¹³ p‘ɛ²¹|||ᴀ³³nu⁵⁵p‘ɛ²¹
ve̱²¹ p‘ɛ²¹|p‘ɛ²¹ mɯ³³|p‘ɛ²¹ se̱³³|no̱³³ p‘ɛ²¹
tʂ‘u⁵⁵ p‘ɑ²¹|tʂ‘u⁵⁵ p‘ɑ²¹my³³|tʂ‘u⁵⁵ p‘ɑ²¹sᴀ³³|no³³ p‘ɑ²¹
p‘ɑ²¹|p‘ɑ²¹mu̱²¹|p‘ɑ²¹sa³³|no³³ p‘ɑ²¹
tʂ‘ʅ³³ p‘æ³³|tʂ‘ʅ³³ p‘æ³³nɣ²¹|tʂ‘ʅ³³ p‘æ³³se⁵⁵|no⁵⁵p‘æ³³
dza⁴⁴ ts‘ɪ³³|kɒ²¹ n̥ɛ²¹||nɒ³³ ts‘ɪ³³
p‘u³³|tʂ‘ɣ³³ p‘u³³ sɪ⁵⁵ su³³|tʂ‘ɣ³⁵ p‘u³³a³⁵xɣ³⁵su³³|nɔ³³ p‘u³³
tɕ‘e²¹k‘ɛ³³|tɕ‘e²¹k‘ɛ³³nu³³|tɕ‘e²¹k‘ɛ³³ɕe³³|nu̱³³k‘ɣ³³
tɕ‘e²¹k‘ɛ³³|tɕ‘e²¹k‘ɛ³³mɣ̱³³|tɕ‘e²¹k‘ɛ³³ɕie̱³³|nᴀ⁵⁵nu̱³³k‘ɛ³³
kɛ̱³³|tɕ‘ie²¹k‘ɛ³³mu²¹|tɕ‘e²¹k‘ɛ³³ɕie³³|nu³³k‘ɛ³³
k‘ɛr³³|tɕ‘e²¹k‘ɛr³³nu⁵⁵mu²¹|tɕ‘e²¹k‘ɛr²¹sᴀ³³|ᴀ²¹li⁵⁵k‘ɛr³³；nu̱³³ k‘ɛr³³
p‘ᴇ²¹|tɕ‘i⁵⁵p‘ᴇ²¹||a⁵⁵ne³³p‘ᴇ²¹'''}
def save():
 with Path('data/ocr/C305_308_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for p,text in pages.items():
   rows=text.splitlines();assert len(rows)==28,(p,len(rows))
   for i,row in enumerate(rows,1):
    v=row.split('|');w.writerow([p,f'{i:02}']+v+['']*(4-len(v)))
save()
pages[329]='''ŋg‘o³³ dɯ̱⁵⁵；ŋg‘o³³k‘o̱³³|ŋg‘o³³ kɣ³³|dzo²¹
go³³ k‘o̱³³|go³³ kɣ³³|vᴀ̱⁵⁵ dzo²¹
ŋg‘o³³ k‘ɒ³³|ŋg‘o³³ kɛ³³|dzo²¹
ŋg‘u³³ k‘ɛ³³|ŋg‘u³³ kɯ³³|vɑ̱³³ dzu³³
ŋg‘u³³ k‘ə³³|ŋg‘u³³kə̱¹³|mə⁵⁵
ŋgu³³ k‘e³³|ŋg‘u³³ kɣ³³|vɑ¹³ dzo³³
ʔa̱²¹ k‘ə̱³³|ʔa²¹ k‘o¹³|vɛ⁵⁵dʑɒ³³
qɒ²¹ tɕ‘ɛ²¹|qɒ²¹ kɯ⁵⁵|ne²¹ tsb²¹
gu³³ hã⁴⁴|gu³³ kə³³|tɕ‘ɪ̱²¹
go²¹ k‘ᴀ²¹|go²¹kɯ⁵⁵|tso²²
go²¹ k‘ɛ²¹|go²¹ kɯ̱⁵⁵ lu̱⁵⁵|dzo²²
go¹³ tɕ‘i¹³|go¹³pu¹³|vo⁵⁵ ɣɒ¹³
gɒ¹³ k‘i⁴⁴|gɒ³⁵ ko⁵⁵|dzɒ²¹
ʔgɔ²¹ po⁵³|ʔgɔ²¹koŋ⁵³|vɔ⁴⁴ zɔ¹³
go³³ k‘er³³|go³³ kə³³|vie̱²¹ dʑo²¹
ɣɑ²¹ p‘e²¹|ɣɑ²¹ gɯ⁵⁵ ko³³|dzɑ⁵⁵
go²¹ p‘ɛ³³|go²¹ ky²¹|dzo³³
go²¹ p‘ɛ³³|go²¹ kɯ⁵⁵|ve̱²¹ dzo³³
gu²¹ p‘ɑ²¹|gu²¹ ko³³|ʑœ²¹ dzu⁵⁵
gu²¹ p‘ɑ²¹|gu²¹ kɯ²¹|dzu⁵⁵
gɑ⁵³ p‘æ³³|gɑ⁵³ ko⁵⁵|ve⁵⁵dzɑ³³
gɣ³³ ts‘ɪ³³|g‘ɣ³³ tɕo³³|vi⁵⁵ dza³³
gɣ³³ p‘u³³|gɣ³³ ko³³|vo⁵⁵ dza³³
go³³k‘ɛ³³|go³³kɣ³³|ve̱²¹dzo²¹
go³³nie³³|go³³kɣ̱³³|vie²¹dzo³³
go³³k‘ɛ³³|go³³kɣ̱³³|ve̱²¹dzo²¹
go³³k‘ɛr³³|go³³kɣ³³|vᴀ̱²¹dzo²¹
ɣɑ²¹p‘ᴇ²¹|ɣɑ²¹ku²¹|dzɑ⁵⁵'''
save()
pages[330]='''ɕe⁵⁵ dzo³³；ɕe⁵⁵ts‘o³³|ɕe⁵⁵ dzo³³ nu³³|be⁵⁵ t‘o³³|be⁵⁵ t‘o³³
xɣ̱⁵⁵ ts‘o³³|xɣ̱⁵⁵ ts‘o³³ bu²¹|be²¹ t‘o³³|be²¹ t‘o³³ mo̱²¹
xe̱⁵⁵ ɬɛ̱³³|xe̱⁵⁵ ɬɛ̱³³ ndz‘u²¹|be⁵⁵ t‘o³³|be⁵⁵ t‘o³³
sɪ²¹ ts‘u³³|sɪ²¹ ts‘u³³ no³³|bɑ³³ ti³³|vɑ̱²¹ tɕ‘i³⁵ tu³³ bɑ̱³³tɪ³³
xɔ²¹ ts‘o³³|xɔ²¹ tso²¹ nɔ⁵⁵|ʔi⁵⁵ ts‘ə³³|ʔi⁵⁵ ts‘ə³³
ɕe²¹ ts‘e²¹|ɕe²¹ ts‘e²¹ nu³³|ɕe²¹|vɑ³³ tɒ³³
no⁵¹ dʑo⁵¹|no⁵¹ dʑo⁵¹ mə³³|vi³³ t‘ɑ̱²¹|
xɒ̱³³ ts‘u²¹|xɒ̱³³ ts‘u²¹ nɒ²¹ qo²¹|mɪ⁵⁵ t‘ɒ²¹|mɪ³³ t‘ɒ²¹ dzi³³ tu²¹
ɕær²¹³ ts‘u⁵⁵pɯ⁵³|ɕær²¹³ ts‘u⁵⁵pɯ³³|dʑu̱⁵⁵tʂ‘ær³³|dʑu̱⁵⁵tʂ‘ær³³ ṃ²¹
xɯ⁵⁵ ts‘i²²|xɯ⁵⁵ ts‘i²² no³³|mi⁵⁵ t‘o²¹|si̱³³ dzi³³ mi⁵⁵ t‘o²¹
no³³ dzu²² ɪ⁵⁵ ku̱⁵⁵|no³³dzu²²nᴀ⁵⁵ko²²|mɪ⁵⁵t‘o²¹|mɪ⁵⁵t‘o²¹ mo²²
vɣ¹³ p‘ɣ̱²¹|vɣ¹³ p‘ɣ̱²¹ nɣ³³|ts‘ɣ¹³ mɣ̱³³|tsɣ¹³ mɣ²¹ zo¹³
ts‘a²¹ ba¹³|ts‘a²¹ ba¹³ nɷ²¹|ʔɒ⁵⁵ mu⁵⁵|ʔa⁵⁵ k‘o⁴⁴
vɔ²¹|vɔ²¹ mɔ¹³|t‘ɑn⁴⁴|mu⁴⁴ kø²¹
no⁵⁵ dʑu̱³³ n̥e̱²¹|no⁵⁵ dʑu̱³³ no⁵⁵|ᴀ⁵⁵ t‘⁵⁵|ᴀ⁵⁵ dʑə²¹ bᴀ³³
ɑ⁵⁵ tʂ‘o³³|ɑ⁵⁵ tʂ‘o³³ dzɪ³³ mɑ³³|ɑ⁵⁵ t‘ɑ²¹|ɑ⁵⁵ t‘ɑ²¹ lɑ⁵⁵ wo²¹
ᴀ³³ ts‘u⁵⁵|ᴀ³³ ts‘u⁵⁵ ṃ²¹ gᴀ²¹|ᴀ³³ t‘o²¹|ᴀ³³ t‘o²¹
ɑ̱³³ ts‘o̱³³|ɑ̱³³ ts‘o̱³³ vɯ⁵⁵ du̱³³|ɑ³³ t‘o²¹|si̱³³ dɑ³³ ɑ⁵⁵ t‘o²¹
ᴀ⁵⁵ ts‘o³³||ɑ⁵⁵ t‘u²¹|ɑ⁵⁵ t‘u²¹
a⁵⁵ ts‘o³³|a⁵⁵ ts‘o³³ neŋ⁵⁵|ɑ⁵⁵ t‘u²¹|sɪ̱³³xu⁵⁵ɑ⁵⁵t‘u²¹
s̱ʌ⁵³ pv̱³³|s̱ʌ²¹ pv̱³³ nɣ³³|mv̱⁵⁵ t‘ɑ³³|sɪ⁵³ tʂ‘ɷ³³ mv̱³³t‘ɑ³³
xa⁵⁵ ts‘ɒ³³|xa⁵⁵ ts‘ɒ³³pu²¹ tɣ²¹|dzɪ⁴⁴ mu³³|dzɪ⁴⁴ mu³³
vi³³ mo²¹|vi³³ mo²¹ kɣ²¹ tɣ²¹|du³⁵ mu³⁵|pa²¹ li³³
no⁵⁵dzu³³|no⁵⁵du³³pu̱²¹|te⁵⁵|ɬᴀ³³gu̱²¹
no⁵⁵dzu³³|no⁵⁵dzu³³no⁵⁵|tᴀ⁵⁵tie⁵⁵|t‘ᴀ³³gu̱²¹
nu⁵⁵dzu³³|no⁵⁵dzu³³no⁵⁵|ti⁵⁵|
no⁵⁵tsu³³|no⁵⁵dzu³³no⁵⁵|bᴀ⁵⁵tie⁵⁵|
ɬi⁵⁵tsu³³||ɑ⁵⁵t‘ɑ²¹|'''
save()
pages[331]='''du⁵⁵ mu³³|be⁵⁵ t‘o³³ s̱ə³³|ʔo³³kɣ̱²¹tʂo̱²¹du⁵⁵mu³³
be²¹ t‘o³³ zo³³|be²¹ t‘o³³ s̱ə³³|di⁵⁵ mu³³
be⁵⁵ t‘o³³ zo³³||dʏ⁵⁵ mi³³
bɑ̱³³ tɪ³³ zu³³|mo³³ bɑ̱³³ tɪ³³|ʔɪ³³ ts‘ɛ³³ ɕɪ²¹
ʔi⁵⁵ts‘ə³³ ɯ³³|ʔi⁵⁵ts‘ə³³ s̱ə⁵⁵|ʔɯ⁵⁵tʂ‘ə³³xɔ²¹
ɕe²¹ bɑ⁵⁵||ŋu³³tʂ‘e³³ɕe³³
vi³³ t‘a̱²¹ za̱²¹|vi³³ t‘a̱²¹ ɕi̱³³|ʔə²¹tɯ³³tʂ‘o⁵¹vi³³ta̱²¹
mɪ⁵⁵t‘ɒ²¹ zɒ²¹|mɪ⁵⁵t‘ɒ²¹ŋɛ²¹mɑ³³|o⁵⁵to²¹xɣ³³
dʑu̱⁵⁵tʂ‘ær³³zɪ³³|du⁵⁵tʂ‘ær³³ ṃ²¹|ʑɪ³³ go²¹ tʂær²¹³ɕɪ²¹
mi⁵⁵ t‘o²¹ zo²¹|mi⁵⁵t‘o²¹ŋᴀ²¹dɯ³³mo³³|o⁵⁵ko³³tʂ‘u̱³³xɯ²²
mɪ⁵⁵ t‘o²¹ zo²¹|mɪ⁵⁵ t‘o²¹ʔᴀ⁵⁵tʂ‘ɯ²²|ɪ⁵⁵ ts‘ɛ²¹ xɯ²²
ts‘ɣ¹³ mɣ̱²¹ zo¹³|ts‘ɣ¹³ mɣ̱²¹ xᴀ³³|dᴀ̱²¹ te̱³³
ʔɒ⁵⁵mu⁵⁵tẽ⁵⁵ɒ²²|ʔɒ⁵⁵mu⁵⁵xɪ³³mɒ³³|ʔɒ⁵⁵ ti⁵⁵
t‘ɑŋ³³ mi⁴⁴|t‘ɑŋ¹³ moŋ¹³|mɔ⁴⁴sui⁴⁴t‘ɑŋ³³
ᴀ⁵⁵t‘i⁵⁵ ʑo̱³³||dʑe²¹t‘ᴀ²¹
ɑ⁵⁵ t‘ɑ²¹ zɑ²¹||ʔy²¹dy⁵⁵tʂ‘o³³ɑ⁵⁵t‘ɑ²¹
ᴀ³³ to²¹ lei⁵⁵|ᴀ³³ to²¹ tʂ‘ɛ⁵⁵|m̥²¹dy¹³tʂ‘u⁵⁵ᴀ³³t‘o²¹
ɑ⁵⁵t‘o²¹ zo²¹|ɑ⁵⁵t‘o²¹tʂa̱³³|ɑ⁵⁵t‘o²¹vɯ⁵⁵ts‘ə³³tʂ‘o³³du³³
ɑ⁵⁵t‘u²¹ ʔiɑ⁵⁵|ɑ⁵⁵t‘u²¹ s̱ʅ⁵⁵|ŋ²¹gɑ²¹tʂ‘o³³du̱⁵⁵
ɑ⁵⁵t‘u²¹ zu²¹|ɑ⁵⁵t‘u²¹ s̱ʅ⁵⁵|ŋ²¹gɑ²¹tʂ‘o³³a⁵⁵t‘u²¹
mv̱³³t‘ɑ³³zɑ³³|tʂ‘ɷ³³k‘i³³mv̱³³t‘ɑ³³|dʑʅ²¹dze³³mv̱³³t‘ɑ³³
dzɪ⁴⁴ mu³³ zɣ³³|mu²¹ tʂ‘ʅ³³|ʔɒ³³tɕ‘ɒ³³dzɪ⁴⁴mu³³zɣ³³
du³⁵ mu³³ zɣ³³|du³⁵ mu³³ mɛ²¹ tʂ‘u̱³³|ɪ³³tɕ‘i³⁵tɕ‘u̱³³mu³³
fa⁵⁵te⁵⁵zo³³|fa⁵⁵te⁵⁵ɕɛ⁵⁵|gɣ²¹t‘ᴀ²¹
fᴀ⁵⁵tie⁵⁵zo³³|fᴀ⁵⁵tie⁵⁵sɛ⁵⁵|gɣ²¹t‘ᴀ²¹
ti⁵⁵zo³³|li⁵⁵sɛ⁵⁵|dʑie²¹t‘ᴀ²¹
ᴀ⁵⁵tie⁵⁵zo³³||tɕe²¹t‘ɒ²¹
ᴀ⁵⁵t‘ɑ²¹zɑ²¹||ɑ⁵⁵t‘ɑ²¹li̱²¹'''
save()
