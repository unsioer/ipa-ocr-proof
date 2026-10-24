# coding: utf-8
import csv,json,pathlib,datetime
P=pathlib.Path('data/ocr')
batch='C317_320'
rows={340:'''dzu³³|sɪ̠²¹ po̠²¹|mo³³ tɕ‘ə³³|sɪ̠²¹ bo̠²¹dzɪ̠⁵⁵
dzu³³|sɪ̠²¹ pu̠²¹|mo³³ tɕ‘ə³³|sɪ²¹ pɣ̠⁵⁵
dzu³³|sɪ̠²¹ lo³³||sɪ̠²¹ dʑi⁵⁵
dzo³³||mu³³ sɪ³³|
dzo³³|||sɪ̠³³ bo³³
sɪ³³ t‘u¹³||mo³³ȵɣ⁵⁵ 或 mo³³çi³³|sɪ³³ p‘ie³³
dʐʅ²¹|ʂʅ⁵¹ t‘ɯ³³|mɒ̠³³ p‘i⁵⁵|ʂʅ⁵¹ ko⁵¹ p‘i̠²¹
tsɛ⁵⁵ tsi²¹|zuɯ²¹ sɪ̠³³|mɒ³³ tɕɛ²¹|sɪ̠³³ mu³³
dzo³³|hæ̠r²¹³ sei³³|xuᴀ̠²¹³ tɕ‘æ̠r³³|sei⁵⁵ dʑɪ⁵⁵
dzo²¹|sɪ̠³³ ts‘ɛ̠²¹ liᴀ̠⁵⁵|mo³³ k‘ᴀ²¹ ts̠‘o²²|sɪ̠³³dzɪ²¹bu̠³³zo²¹
dzo²¹|si³³ t‘ɯ²²|mo³³ bɪ²²|si³³ dʑi²¹ nᴀ²¹
dzu¹³|çi¹³ mo̠²¹|mo³³ bɛ̠⁵⁵|dzu¹³ çi̠³³
dzu⁴⁴|çi̠³³ mɒ³³|mɒ³³ tsa³³|ga³⁵ bo²¹ ɒ²²
zoŋ²¹|si¹³ ba¹³||si¹³ kaŋ⁴⁴
t‘o²¹ dz̠o³³|sɪ̠³³ lu̠³³||sɪ³³ bo³³ dzɪ²¹
çy⁵⁵ t‘ɪ̠²¹|sɪ³³ dɑ⁵⁵|mɑ⁵⁵ k‘ɯ²¹|sɪ³³ ko³³ le⁵⁵
xu⁵⁵ p‘ɯ⁵⁵|sɪ⁵⁵ do³³||
dʑi²¹|si³³ po³³|mo³³ tɕ‘i³³|sɪ̠³³ pə⁵⁵ dzɪ²¹
|sɪ̠³³ du⁵⁵|mu⁵⁵ ȵi²¹|sɪ̠³³ du⁵⁵ my³³
tso¹³ tsɪ³³|dzɪ⁵⁵||
|lo³³||
sɪ̠³³ t‘u³³|sɪ³³ du²¹sɪ³³tɕa³³|ma³³ ni⁴⁴|
sɪ̠³³ t‘u³³|sɪ³³ du²¹ tɪ̠³³tɕɛ³³|ma³⁵ ni³³|sɪ³³ ʑɪ̠⁵⁵ pɛ³³
dzo³³t‘e³³|ʑɛ²¹mo²¹|mo⁵⁵p‘a³³|si³³be³³k‘ɣ³³
dzo³³t‘e³³|çi̠³³dɣ²¹|mo⁵⁵bi³³|çi̠³³bu̠³³dʑi²¹
dzo³³t‘ie³³|çi̠³³dɣ³³|mo⁵⁵ts‘ɛ⁵⁵|çi̠³³dzɣ³³vi³³
dzo³³zo³³|çi̠³³dɣ²¹|mo⁵⁵ts‘ɛr⁵⁵|çi̠³³bo³³tçi²¹
çy⁵⁵t‘i²¹|sɪ³³dɑ⁵⁵|ma⁵⁵k‘ɯ²¹|mu¹³ts̠a³³'''}
def save():
 with (P/f'{batch}_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for n,t in rows.items():
   ls=t.splitlines();assert len(ls)==28,(n,len(ls))
   for i,l in enumerate(ls,1):
    vs=l.split('|');w.writerow([n,f'{i:02}']+vs+['']*(4-len(vs)))
save()
rows[341]='''sɪ̠²¹ʂu³³mu²¹|sɪ̠²¹ndʐ‘e³³|ɣɣ̠⁵⁵
sɪ̠²¹ʂu³³mu²¹|sɪ̠²¹dʐe³³|ɣɣ̠⁵⁵
sɪ̠²¹zi⁵⁵mɣ²¹|sɪ̠²¹ndʐ‘e³³|ɣe̠⁵⁵
|sɪ²¹ndʐ‘ɪ³³|ɣɯ̠²¹
si̠³³mu²¹|sɪ̠²¹ndʐ‘o³³|dʐɯ̠¹³
sɪ³³ ɣɪ¹³ mi²¹|sɪ³³ ndʐɣ³³|ʑi¹³
ts̠ɯ²¹ m̥³³|çə¹³|ɣɯ⁵⁵
si³³ mu³³|ʂi⁵⁵ dzɪ̠²¹|ɣɣ̠²¹
tsei⁵⁵ muɪ²¹|sei³³ dʑə³³|ɣə⁵⁵
sɪ̠³³ mu³³ zo²¹|dzɪ̠²¹ bu̠³³|ɣo̠²¹
sɪ̠³³ ʑi̠²¹mu²²|sɪ̠³³ dzɯ̠²¹|ɣɯ̠²¹
tɕu⁵⁵ mi¹³|dzu¹³ çi̠³³|dʑu⁵⁵
tsɒ³³ k‘i⁴⁴|çi̠³³ dzɒ³⁵|ɣo⁴⁴
zui²¹||ts̠u⁴⁴
tçe̠²¹ ʑi̠²¹pə̠²¹|sɪ³³ dʐe³³|ɣə²¹
|bɑ²¹ dʑy²¹|ø²¹
||ᴀ³³ ɣɯ¹³
si³³ muɯ³³|dʐə²¹|və²¹
|nɑ²¹ dʐɯ²¹|ʑye²¹
tçy⁵⁵ mu¹³||ɣə²¹
fv⁵⁵ çi⁵³|çe²¹ tsɪ³³|ɣɣ³³
sɪ̠³³zɪ̠⁵⁵mo⁴⁴|dʐ‘o³³zɣ³³|ʑi⁵⁵
sɪ³³ ʑɪ̠⁵⁵mo²¹|sɪ³³ndʐo³³|ʑi⁵⁵
si³³ts‘ɛ²¹|ᴀ²¹dʐe³³|ɣɣ²¹
tçe̠²¹ʑi²¹pɣ̠²¹|çi̠³³dʐe²¹|ɣɣ̠²¹
ʑi²¹pɣ̠²¹|çi̠³³dʐe³³|ɣɣ̠²¹
tçe̠²¹ʑi²¹bɣ̠²¹|tᴀ³³tçe³³|ɣɣ̠²¹
tçy⁵⁵mu¹³|ty²¹|ʑy²¹'''
save()
rows[342]='''ɣɣ̠⁵⁵ mo̠²¹|ɣɣ̠⁵⁵ zo³³|gɣ̠²¹ nə̠⁵⁵ ɣɣ̠⁵⁵|tɕ‘ə²¹
ɣɣ̠⁵⁵ mo̠²¹|ɣɣ̠⁵⁵ zo³³|dʐe²¹ nə̠⁵⁵ɣɣ⁵⁵|tɕ‘ə²¹
ɣe̠⁵⁵ mo²¹|ɣe̠⁵⁵ zo³³|gɛ³³ nə̠⁵⁵ɣe̠⁵⁵|ts̠‘ʅ²¹
ɣɯ̠²¹ ɬo̠³³|ɣɯ̠²¹ zu³³|bɪ³³dʑɪ³³dʐu³³ɣɯ³³|tɕ‘ɛ²¹
dʐɯ̠¹³ tə⁵⁵|dʐɯ̠¹³ zu³³|ŋg‘u²¹tçie⁵⁵dʐɯ̠¹³|ts̠‘ə²¹
ʑi¹³tɕ‘y¹³mo⁵⁵|ʑi¹³ bɑ⁵⁵||k‘e²¹
ɣɯ⁵⁵ mɒ³³|ɣɯ⁵⁵ ʑa̠⁵⁵|fi̠³³dʑi³³gu̠⁵⁵ɣɯ⁵⁵|tɕ‘i³³dʐɒ³³
ɣɣ̠²¹ ʑɛ²¹mɑ³³|ɣɣ̠²¹ ȵɛ⁵⁵zɒ²¹|tɕe²¹ ɣɣ̠²¹|tɕ‘ɛ²¹
ɣə⁵⁵ to³³|ɣə⁵⁵ zɪ³³|sei⁴⁴dʑɪ⁴⁴dʐə⁴⁴ɣə⁵⁵|tɕ‘ə̠²¹³
ɣo̠²¹ mo³³|ɣo̠²¹ zo²¹|tçi²²bi²¹dzɪ²¹ɣo²¹|ts̠‘ɛ̠²²
ɣɯ̠²¹ to³³ mo²²|ɣɯ̠²¹ zo²¹|çɪ³³ dzɪ̠²²gu̠²¹ɣɯ̠²¹|tçi³³ts̠o²²
dʐu⁵⁵ ʑi¹³|dʐu⁵⁵ zo¹³||tɕ‘ᴀ̠³³
ɣo⁴⁴ mɒ³³|ɣo⁴⁴ zɒ⁴⁴|ɣo⁴⁴dɒ⁴⁴mɒ³³|tsa³³
ts̠u⁴⁴ du¹³|ts̠u⁴⁴ ʑa⁴⁴|ts̠u⁴⁴|me²¹
ɣə̠²¹ to⁵⁵mo²¹|ɣə̠²¹ zo̠³³|çe⁵⁵dʐe⁵⁵dzɪ̠²¹ɣə̠²¹|ts̠‘er²¹ po̠²¹
ø²¹ nɑ⁵⁵ tɑ³³|ø²¹ ka²¹|ʔy⁵⁵by⁵⁵gu̠²¹ø²¹|k‘ɯ⁵⁵
ᴀ³³ ɣy¹³ to³³|ᴀ³³ ɣy¹³ zo̠²¹||k‘ɯ³³
və²¹mo³³dɛ²¹dʑi²¹|və²¹ zo²¹|dʑi³³bə³³tsɪ⁵⁵və²¹|tɕ‘i³³ zo²¹
ʑye²¹ uɑ²¹|ʑye²¹ ʔiɑ⁵⁵||kə²¹ ts‘ɪ⁵⁵
ɣə²¹ ɣuɑ²¹|ɣə²¹ ʔiɑ⁵⁵||ko²¹ tɕ‘i⁵⁵
ɣɣ³³ ɣæ³³|ɣɣ³³ zɑ³³|dʐʅ²¹by³³qɣ⁵⁵ɣɣ³³|tɕ‘i³³ zɑ³³
ʑi⁵⁵ mo⁵⁵|ʑi⁵⁵ zɣ³³||ti⁴⁴ dʑi³³
ʑi⁵⁵ mo²¹|ʑi⁵⁵ zɣ³³||çi³³
ɣɣ̠²¹to⁵⁵mo²¹|ɣɣ̠²¹tçi⁵⁵zo³³|dʑi⁵⁵ɬᴀ²¹dʐʅ²¹ɣɣ²¹|k‘ɛ²¹
ɣɣ̠²¹to⁵⁵mo²¹|ɣɣ²¹zo³³|çe⁵⁵dʐe⁵⁵dʐʅ²¹ɣɣ²¹|tɕ‘ɛ²¹
ɣɣ̠²¹to⁵⁵mo²¹|ɣɣ̠²¹zo³³|çe⁵⁵dʐe⁵⁵dʐʅ²¹ɣɣ²¹|tɕ‘ɛ³³
ɣɣ̠²¹do⁵⁵mo²¹|ɣɣ̠²¹bu̠³³zo³³|çe⁵⁵tɕe⁵⁵tsɪ̠²¹ɣɣ̠²¹|ts‘ɛr²¹
ʑy²¹ta³³|ʑy²¹|ʔi⁵⁵by⁵⁵gu̠²¹ʑy̠²¹|k‘ɯ⁵⁵ts̠ɑ³³'''
save()
rows[343]='''so⁵⁵lo³³tɕ‘ə²¹|ɣᴀ̠⁵⁵ tɕ‘ə²¹|tɕ‘e̠⁵⁵ne̠³³tɯ⁵⁵tɕ‘ə²¹
tɕ‘ə²¹|mu²¹t‘e³³tɕ‘ə²¹|tçi³³nə̠³³tɯ⁵⁵tɕ‘ə²¹
ts̠ʅ²¹|ɣᴀ̠⁵⁵ ts̠‘ʅ²¹|ɣᴀ̠⁵⁵ ts̠‘ʅ²¹
tɕ‘ɛ³³|tɕ‘ɛ³³ sɛ³³ɬ‘ɪ³³|tɕ‘i³³nə³³nɑ̠²¹tɕ‘ɛ³³
so⁵⁵lo⁵⁵ts̠‘ə⁵⁵|mu²¹ ts̠‘ə²¹|tɕ‘i²¹nə³³t‘ə³³ts̠‘ə⁵⁵
so⁵⁵ lo³³ k‘e³³|mu²¹ k‘e²¹|tɕ‘i⁵⁵ȵi³³ts̠ɑ⁵⁵
tɕ‘i³³ ts̠ɒ³³|ts̠ʅ²¹ ts̠ɒ³³|k‘e⁵¹ ne⁵¹ tɕ‘ə⁵¹ tɕ‘i⁵¹
sɒ³³ lɒ³³ tɕ‘ɛ²¹|tsi⁵⁵ tɕ‘ɛ²¹|tsi⁵⁵ tɕ‘ɛ²¹
tɕ‘æ̠r²¹³|tsei³³ tɕ‘æ̠r⁴⁴|tɕ‘ɪ̠²¹nə³³ti³³ts̠ɛ²²
su³³lo²²ts̠‘ɛ²²|tsi⁵⁵ ts̠‘ɛ²²|tçi²²no̠³³ʂᴀ̠⁵⁵tɕe̠³³
k‘ɛ²² ts̠o²²|tsi⁵⁵ ts̠o²²|tɕ‘i³³ nu̠³³tɯ²²ts̠o²²
bɣ³⁴tɕ‘ᴀ̠³³|mɣ̠²¹tɕ‘ᴀ̠³³çe̠³³|tçe̠³³nu¹³ tso¹³
sɒ³³lɒ³³tɕ‘ɪ²¹|mɯ³³ tsa³³|k‘e²¹no²¹t‘ɯ³³tɯ⁵⁵tsa³³
pu¹³ me²¹|mu²¹ŋdʐu⁴⁴me²¹|k‘e³⁴to⁵³ tɑŋ¹³mo²¹
ʂo⁵⁵ ts̠‘er⁵⁵|tsɪ³³ tɕe³³|ts‘ɪ⁵⁵ ŋə³³tɕe³³
k‘ɯ⁵⁵|k‘ɯ⁵⁵nɪ̠³³ti³³k‘ɯ⁵⁵|k‘ɯ⁵⁵nɪ̠³³ti³³k‘ɯ⁵⁵
k‘ɯ³³|k‘ɯ⁵⁵ni⁵⁵ti¹³k‘ɯ³³|k‘ɯ⁵⁵ni⁵⁵ti¹³k‘ɯ³³
p‘o²¹ tɕ‘i³³|dʑi²¹mɛ³³tɕ‘i³³|tɕ‘i⁵⁵nə³³nə³³tɕ‘i³³
çi²¹kə²¹ts‘ɪ⁵⁵|ᴀ⁵⁵lo³³kə²¹ts‘ɪ⁵⁵|
|dzɪ²¹ʑa³³ko²¹tɕ‘i⁵⁵|
mæ³³tɕ‘i³³zɑ³³|dzɣ⁵³ hi³³zɑ³³|ts‘ɣ³³nɣ⁵⁵pɣ⁵⁵hi³³zɑ³³
çi⁴⁴dʑi³³dʑi²¹|mu²¹ çi³³|
sa³³ lɣ³³çi³³|m̥u²¹ çi³³|
k‘ɛ²¹po̠²¹|ᴀ²¹ȵɯ³³tçe²¹|tçi²¹nɣ³³t‘ᴀ²¹tçe²¹
so⁵⁵lo⁵⁵tɕ‘ɛ²¹|tçi³³tɕ‘ɛ²¹|tɕ‘i⁵⁵nɣ³³t‘ᴀ²¹tɕ‘ɛ²¹
so⁵⁵tɕ‘ɛ⁵⁵|tçi³³tɕ‘ɛ²¹|hᴀ⁵⁵tɕ‘ɛ⁵⁵
so⁵⁵lo⁵⁵ts‘ɛr⁵⁵|tsᴀ³³ts‘ɛr⁵⁵|tsᴀ³³ts‘ɛr⁵⁵
k‘ɯ⁵⁵ts̠ɑ³³|dzɪ²¹k‘ɯ²¹k‘ɯ⁵⁵ts̠ɑ³³|k‘ɯ⁵⁵ȵi³³ti³³na³³k‘ɯ⁵⁵ts̠ɑ³³'''
save()
batch='C329_332'
rows={352:'''mo³³ sɪ³³|lo̠²¹|lᴀ̠⁵⁵ lo̠²¹|ts̠ə³³ lo̠²¹
bu³³ lu²¹|lu̠²¹ ts̠‘o³³|lu̠²¹ ts̠‘o³³zo³³|ts̠ə³³ lu̠²¹
|ɧ‘ɒ³³ lu̠²¹|lᴀ̠⁵⁵ŋg‘ɒ²¹ɧɒ³³lu̠²¹|ɧɒ³³ lu̠²¹
k‘ɑ³³ bu³³|ɣu³³ lu³³|lɑ̠²¹ ɣu³³ lu³³|ɣu³³ lu³³
mə⁵⁵k‘a³³ts̠‘o²¹|sa³³ lo³³|ɣo³³ lo³³|
dzo²¹ kɑ³³|lie³³|lie³³ bɑ⁵⁵|lie³³ ɣe³³
mu̠²¹ luɯ⁵⁵|lɒ̠³³ k‘u̠³³|lɒ̠³³ k‘u̠³³ ʑa̠²¹|m̠²¹ lɒ̠³³k‘u̠³³
bɒ²¹ zɒ²¹|li³³|ts̠o³³ li³³|pɣ³³ li³³
tɕ‘ɪ̠²¹tei³³du⁴⁴|gu³³ lu³³|lᴀ⁵⁵go̠²¹³gu³³lu³³|gu³³ lu³³
ᴀ³³ts̠‘o²²|lɯ̠³³ ɣɯ²¹|lɯ̠³³ ɣɯ²¹ zo²¹|mo²¹ lɯ̠³³ ɣɯ²¹
dzo²² k‘o²²|lɯ̠³³ k‘ɯ̠²²|ku̠³³ k‘ɯ̠²² zo²¹|mo²¹ lɯ̠³³ ku̠²²
dzo³³k‘u⁵⁵tɕ‘u̠²¹|dʑi⁵⁵ lu̠²¹ ʑi¹³|dʑi⁵⁵lu̠²¹ zo¹³|
bɒ³³ ti⁵⁵|gi̠²¹ lu³³|gi²¹ lu³³ zɒ⁴⁴|gi̠²¹ lu³³ mɒ³³
mu¹³di⁵³|kui⁴⁴|kui⁴⁴mi⁴⁴|
dʐᴀ̠³³ bə²¹|lu̠³³ ts̠‘ʅ̠³³ xə³³|lu̠³³ ts̠‘ʅ̠³³|
dzɑ⁵⁵ty⁵⁵ty⁵⁵ko³³lo³³|ʔlo³³ ʂa³³|lɪ̠²¹ wo³³ du⁵⁵|
dzo¹³ ty¹³|ni⁵⁵|lei⁵⁵ ni⁵⁵|
|ni²¹|ni²¹|ni²¹
|lo³³ ts̠ɑ⁵⁵|lo³³ ts̠ɑ⁵⁵ ʔiɑ⁵⁵|
dzu⁵⁵kɯ³³tɯ⁵⁵|lə³³ mu³³|ni⁵⁵ k‘u̠³³ lo³³ mu³³|
tɕ‘i³³ ɑ³³ zɑ²¹|ȵi⁵⁵ zɑ³³|ȵi³³ zɑ³³|
a⁴⁴ zɣ³³|tɕ‘ɒ³³ lɒ³³|li⁵⁵ lo⁵⁵|
a³³ zuɯ³³|tçi⁵⁵ lɪ³³|tɕ‘ɛ³³ lɪ³³|ɣo³³ mo⁵⁵
dzo²¹tɕ‘i³³tɣ⁵⁵|ts‘ɪ³³lu³³|ts‘ɪ³³lu³³|ts‘ɪ³³lu³³
dzo²¹tsɪ²¹|ts‘ɪ̠³³lɯ³³|lie̠²¹ts‘ɪ³³lɯ³³|dzu̠²¹ts‘ɪ³³lɯ³³
dz̠o²¹tsa²¹tɣ³³|ts̠‘ʅ̠³³lu̠³³|lie̠²¹ts̠‘ʅ̠³³lu̠³³|dzu̠²¹ts̠‘ʅ̠³³lu³³
dzo²¹ts‘ᴀ³³tɣ³³|sɛr³³lu³³|lu³³tsɪ³³|tsᴀ⁵⁵mo³³
dzɑ⁵⁵ty⁵⁵|ɣu³³dṵ⁵⁵|ɣo³³dṵ⁵⁵|'''}
save()
rows[353]='''lo̠²¹ ɬu³³|lo̠²¹ dʑi²¹|lo̠²¹ dzɑ̰²¹
lu̠²¹ do⁵⁵|lu̠²¹ dʑi²¹|lu̠²¹ dzɑ̰²¹
|lu̠²¹ dʐe̠²¹|lu̠²¹ dʐɒ²¹
ɣu³³ lu³³ nɪ³³|ɣu³³ lu³³ts̠‘ɑ̠³³|ɣu³³ lu³³dʐɛ²¹
ɣo³³ lo³³ ɬɔ⁵⁵|ɣo³³ lo³³ tɕ‘a̠³³|ɣo³³ lo³³dʐə²¹
lie du¹³|lie ts̠‘u³³ ko¹³|lie¹³ dʐe̠²¹
lɒ³³k‘ṵ³³ ne⁵¹|lɒ³³k‘ṵ³³ nio⁵¹|kɒ̠³³k‘ṵ³³dʐə³³
li³³ pu⁵⁵|li³³ tsɒ⁵⁵zi²¹|li³³ ts̠i²¹
gu³³lu³³mɪ⁵⁵p‘ɪ³³|gu³³lu³³nᴀ³³ts̠o⁴⁴|gu³³lu³³dʐæ̠¹³
lɯ̠³³ɣɯ²¹ne̠³³bᴀ⁵⁵|lɯ̠³³ɣɯ²¹tɕ‘e̠³³|lɯ̠³³ɣɯ²¹ts̠ᴀ²²
lɯ̠³³k‘ɯ̠²²dzo²²tɯ²²du²¹|lɯ̠³³k‘ɯ̠²²ni³³|lɯ̠³³k‘ɯ̠²²dʐɛ²²
dʑi⁵⁵lu̠²¹dɣ¹³|dʑi⁵⁵lu̠²¹ts‘o⁵⁵|dʑi⁵⁵lu̠²¹dʐu³³
gi̠²¹lu³³dɯ⁴⁴|gi̠²¹lu³³dzɒ³⁵|gi̠²¹lu³³sɪ⁵⁵
kui⁴⁴ ts̠u²¹|kui⁴⁴ loŋ⁵³|kui⁴⁴ tçi¹³
lu̠³³ts̠‘ɪ³³tə²¹||lu̠³³ts̠‘ʅ̠³³dʐɛ̠r²¹
wu³³du⁵⁵k‘ṵ⁵⁵dṵ⁵⁵|wu³³du⁵⁵bɣ̠³³|wu³³du⁵⁵çy²¹
|ni⁵⁵mɛ³³|ni⁵⁵ çy³³
ni²¹mi³³du²¹|ni²¹ bi̠³³|ni²¹ sə²¹
ts̠‘ʅ̠⁵⁵ dṵ⁵⁵||lo³³ syi²¹
lo³³ k‘ṵ⁵⁵|lo³³ kɑ⁵⁵|lo³³ suɯ²¹
ȵi⁵³ k‘v̠²¹|ȵi³³nɣ³³mɣ⁵³|ȵi²¹ sɣ³³
tɕ‘o³³lo³³ȵɛ³³du³³|tɕ‘o³³go³³|
tɕ‘ɛ³³lɪ³³du̠³³||lɪ³³dzɪ̠³³dzɛ³³ma³³
ts‘ɪ³³lu³³du³³|ts‘ɪ³³lu³³tɕ‘e⁵⁵zo³³|ts‘ɪ³³lu³³dʐɛ²¹
ts‘ɪ̠³³lɯ³³tɣ²¹|ts‘ɪ³³lɯ³³çe⁵⁵|ts‘ɪ³³lɯ³³çe²¹
ts̠‘ʅ̠³³lu̠³³lu⁵⁵tɣ²¹|ts̠u̠³³lu̠³³kᴀ⁵⁵tɕ‘e³³|ts̠‘ʅ̠³³lu̠³³dʐɛ²¹
lu³³ts‘ɪ³³tɣ²¹|lu³³ts‘ɪ³³ts‘ᴀ³³|lu³³ts‘ɪ³³tsɛr²¹
|ɣu³³dṵ⁵⁵çy²¹|tɕ‘i⁵⁵ɣɯ⁵⁵dṵ²¹'''
save()
rows[354]='''be²¹ ts‘e²¹|ts‘e²¹ȵe⁵⁵|ts‘e²¹ mo̠²¹ du³³|ts‘e²¹p‘e³³
be²¹ ts‘e²¹|ts‘e²¹ȵe⁵⁵|ts‘e²¹ mo̠²¹ du³³|ts‘o³³p‘e³³
bo²¹ ts‘ɛ²¹||bo²¹ ts‘ɛ²¹|lo³³ ts‘ɛ²¹
ts‘ɪ³³ dɣ³³|ts‘ɪ³³ nɪ̠³³|ts‘ə³³ po³³|ts‘u³³ p‘i²¹
ts‘ɯ²¹ dɯ³³|ts‘ɯ²¹ də⁵⁵|ts‘ɯ²¹ɯ²¹|ts‘u²¹ sə³³
bie²¹ ts‘e²¹|bie²¹ ts‘e²¹ʑy³³||ti¹³ ts‘e³³
ts̠‘u̠³³luɯ⁵⁵mɒ³³dṵ²¹|ts̠‘u̠³³luɯ⁵⁵te̠²¹dṵ³³|ts̠‘u̠³³luɯ⁵⁵mɒ³³dṵ²¹|ts̠‘a²¹ te²¹
ts‘ɯ²¹|ts‘ɯ²¹ ɣɯ²¹|ts‘ɯ²¹ du²¹|ts‘ɒ²¹ pi²¹
ts‘u̠²¹ du³³|ts‘ɪ̠²¹ lᴀ⁵⁵|ts‘ɪ²¹ po³³|ts‘u³³ p‘ei²²
ts‘i²² duɯ²¹|ts‘i²² ti⁵⁵to²²|ts‘i²² duɯ²¹pi³³kᴀ³³|ts‘o²¹ p‘i²¹
tɕ‘ɪ²² gɛ²²|tɕ‘ɪ²² du²¹|tɕ‘ɪ²² du²¹|ts‘o²¹ p‘ɪ²¹
ts‘u³³ sᴀ̠¹³|ts‘u³³ ɣɣ¹³|ts‘u³³ sᴀ̠³⁴|çi̠³³ p‘ᴀ̠³³p‘e¹³
ts‘ɷ²¹ dɯ³⁵|ts‘ɷ²¹ dɯ⁴⁴|ts‘ɷ²¹ dɯ⁴⁴|p‘i⁴⁴ du⁴⁴
sui¹³|sui¹³ mə²¹|sui¹³|sa⁵³ ka¹³
ts̠‘ə²¹ ȵe̠²¹||ts̠‘ə²¹ ȵe̠²¹tə²¹|ts̠‘o³³ p‘i³³
tçi⁵⁵ lṵ²¹|tçi⁵⁵ fi⁵⁵|tçi⁵⁵ ma³³lu̠³³|tse⁵⁵le⁵⁵by⁵⁵
||kei³³ kei³³bei³³|
ts‘ə³³ mə³³|ts‘ə³³ mə³³|tsə³³ku²¹|ts‘o²¹ si⁵⁵
ts‘y⁵⁵ gɑ⁵⁵||ts‘y⁵⁵k‘ṵ²¹|ts‘u²¹ sɪ²¹lɑ²¹
ts‘ɯ⁵⁵ guɑ⁵⁵||la²¹ts‘ɯ⁵⁵|ts‘u²¹kɯ³³sɪ²¹
tɕ‘i⁵³ dzɣ²¹|do⁵³ dɣ²¹|sɪ²¹ k‘ɒ²¹|ts‘ɑ³³ pɛ⁵⁵
bo²¹ts‘i³³|||ti⁴⁴ p‘i³³
ti³³ p‘i³³|ti²¹ sɪ̠⁵⁵|ts̠‘ɯ³³ ti³³ p‘i³³|ti³³ p‘i³³
ts‘ɣ²¹du³³|ts‘ɣ²¹dɣ²¹|ts‘ɣ²¹po³³|ts‘o³³p‘e³³
ts̠‘ɣ²¹dʐɛ²¹|ts‘ɣ²¹ dɣ²¹|ts‘ɣ²¹mo²¹lu⁵⁵du³³|ts‘o³³p‘ie³³
ts̠‘ɣ²¹gɛ²¹|ts‘ɣ²¹ dɣ²¹|ts‘ɣ²¹m̠²¹po³³|ts̠‘o³³p‘e³³
tɕ‘e²¹xie²¹tsu³³|ts‘ɣ²¹ dɣ²¹|ts‘ɣ²¹mo²¹pie³³|ts‘o³³p‘ie³³
tɕ‘i⁵⁵ɣɯ⁵⁵dṵ²¹||tɕ‘i⁵⁵ɑŋ³³lo³³|tsɑ⁵⁵lɑ⁵⁵by⁵⁵'''
save()
rows[355]='''te̠⁵⁵ sɪ̠²¹|k‘ə²¹ tɕ‘u²¹|k‘ᴀ³³lu³³
ts‘o³³ sɪ̠²¹|du̠²¹ mo̠²¹|
|mo³³ ɣᴀ̠⁵⁵|
|lɑ̠²¹ dzu³³|
ts‘u³³ tie̠¹³lo̠³³|k‘ɑ³³ ts̠‘ə²¹|buɯ⁵⁵ k‘ɑ²¹
ti²¹ sɪ⁵⁵||go²¹ di²¹
ts̠‘a²¹ te²¹lɛ⁵⁵ʂʅ̠³³||k‘ɒ³³ k‘ṵ³³
ts‘ɒ²¹mu³³ti⁵⁵tu²¹|lɒ²¹ du²¹|pɪ²¹ lo̠²¹
ts‘u³³ tei⁵⁵ ȵɪ⁵⁵|muɯ³³ lo̠²¹|pei³³ lo̠²¹
ts‘o²¹ ti⁵⁵to²²|ku̠²¹ le̠²¹|tɕ‘e̠³³ ts̠‘o²¹
lɪ̠²¹ ȵɪ²¹|ku³³ lᴀ²²|ᴀ³³ pɯ⁵⁵
çi³³ p‘ᴀ̠³³ɣɣ¹³|ku̠²¹ lᴀ̠²¹|k‘o̠²¹ tᴀ̠³³
ti⁵⁵ tsɯ²¹|ʔɒ⁵⁵bɒ³³du⁴⁴|lɒ⁴⁴bu³³du⁴⁴
sa⁵³ gie¹³|di⁵³|ko⁴⁴
ts̠‘o³³ber²¹du²¹|tɕ‘e³³ lo̠²¹|tɕ‘e³³ pə³³
lɪ̠²¹ tɕ‘y⁵⁵ʔvṵ²¹dɑ⁵⁵|ty⁵⁵ko³³lo³³|la³³ lṵ⁵⁵
|bɛ³³ lṵ³³|
ts‘o²¹dɛ²¹lɑ³³t‘u̠³³|k‘ɑ³³ tu̠³³|k‘a̠³³ lu³³
lo³³ t‘y³³||
ts̠‘u²¹ta²¹du⁵⁵|lo²¹ lo³³|
dʐɷ³³ dzɣ̠²¹|k‘ɑ⁵⁵|k‘ɑ⁵⁵
tiɛ²¹ sɪ̠²¹|ma³³ la²¹|pɣ²² to³³
ti²¹ sɪ̠⁵⁵|pi³³ to³³|pi³³ to³³
ts‘o³³lu⁵⁵|tɕ‘e³³tɣ⁵⁵|lᴀ⁵⁵pɛ³³
ts‘o³³tie̠²¹ne̠²¹|tɕ‘e³³tɣ⁵⁵|ᴀ⁵⁵pɣ̠³³
ts‘o³³tie̠²¹nie̠²¹|tɕ‘ie̠³³tɣ⁵⁵|lᴀ⁵⁵pɣ̠³³
ts‘o³³die̠²¹nie̠²¹|lo⁵⁵pᴀ³³|ts‘ᴀ³³pɣ³³
ti²¹dṵ⁵⁵|k‘a³³lo³³|k‘a³³lo³³'''
save()
