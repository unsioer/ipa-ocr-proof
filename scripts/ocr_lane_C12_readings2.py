# coding: utf-8
import csv
from pathlib import Path
P={396:'''ʑi̠³³no̠³³|ŋɡ‘ɣ̠²¹|buɯ̠²¹ɦə³³；bu̠³³hə³³|buɯ̠²¹；bu²¹
ʑi̠³³no̠³³|ɡɣ̠²¹或si̠²¹p‘i⁵⁵|bu̠³³ɦə³³|bu̠²¹
ʑe̠³³no³³|ɡu³³||
ɦɪ³³ɦo³³|sɪ³³p‘i⁵⁵|bu̠³³hɛ³³|bu̠³³
ɦu²¹|mɔ⁵⁵si̠³³|buɯ³³ɦə⁵⁵|buɯ̠³³
ɣɪ³³ho³³|mo²¹t‘u³³|bu³³hi³³|bu³³ɣɪ³³
ʑi⁵¹ʂɒ³³|ɡu̠²¹|ʂɭ⁵¹xi³³|ʑɽ²¹ne²¹
ɬɒ²¹|ku²¹|ʂɒ²¹ʂi²¹|bu³³
ʑɪ³³hʉ̃⁴⁴|sei³³p‘i̠²¹|mɪ⁴⁴sᴀ⁵⁵bə̠²¹³|buɯ³³zɪ³³
i³³ɬo²²|ɡo²¹k‘o³³；si̠³³pĩ²¹|bu̠³³xɛ²²|bu̠³³zo²¹
sɛ²²|ɡo²¹p‘i²¹|buɯ̠²²xɛ²²|buɯ̠²²zo²¹
ʑi⁵⁵|tᴀ̠³³p‘e¹³|miᴀ¹³n̩ᴀ⁵⁵|ts‘ɒ³³çe¹³
nɒ³³|ɡu⁴⁴mɒ³³|mɪ³⁵ʑɪ³³|ts‘ɯ²¹la⁵⁵bo²¹ɒ⁴⁴
i̠⁴⁴ni⁴⁴|sɑŋ⁵³xe¹³p‘i⁵³||
xo²¹mo²¹|ɡo³³po³³|bu³³xie²¹|bu³³mo²¹
hɑ⁵⁵|ɡu̠²¹|ni²¹hi⁵⁵|ni²¹bu²¹
xo³³|ɡu̠²¹|nei¹³hei¹³|
ʑe̠³³|ɡu²¹p‘î²¹|nɪ²¹xɪ³³|buɯ³³nɪ²¹
hu⁵⁵|hi⁵⁵||
|sɪ̠³³t‘ɯ̂³³|miau⁵⁵tsɪ³³|p‘û²¹sa³³
pɪ⁵³n̩i²¹|kuɛ³³tɕɪ⁵³||vi⁵⁵
ʑɪ³³ɬa³³|ɡ‘o³³pu³³|bu̠³³sɑ̠³³|
ʑɪ³³ɬa³³|ɡɣ³³bu³³|bu̠³³ʑi³³|p‘u²¹sa³³
xo³³mo²¹|ɡo³³po³³||bu̠³³mo²¹
ʑi³³xo²¹|ɡo³³p‘ɣ²¹||bu̠³³mo²¹
xo²¹mo²¹|ɡo³³po³³||bu³³ʑo³³
xo²¹mo²¹|ɡo³³po³³||bu³³ʑo³³
xɑ⁵⁵|ɡu̠²¹||n̩i²¹bu²¹''',
397:'''çɔ³³|ʑo̠²¹n̩i²¹|k‘o̠⁵⁵ɣə²¹
çᴀ̃³³|ʑo̠²¹n̩i²¹|
ʂɒ³³|ʑu̠²¹n̩i²¹|k‘u̠⁵⁵ɣə²¹
|ʑu³³n̩²¹|
ʂɔ⁵⁵|ʑo̠³³ni²¹|
çɑ³³|ʑe³³n̩i²¹|
çu̠³³|n̩³³xe⁵⁵|k‘o⁵⁵
çɛ³³|ʑo̠³³ni²¹|ko²¹
çio⁴⁴|ʑu³³n̩ɪ²¹|k‘u⁵⁵tsu̠²¹³
ʂo³³|ʑu̠³³ni³³|k‘u̠²¹tsᴀ̠³³
ʂo³³|buɯ²²ni²²ʑu̠²²ni²²|tsᴀ̠³³k‘u̠²¹
su¹³tɕ‘ᴀ³³|ᴀ³³nɛ̠²¹|k‘u⁵⁵nɛ̠²¹
su⁵⁵mi⁵⁵|ʔɒ³³k‘o⁴⁴|k‘o²²ɡɪ³³
ʂɑŋ¹³||
ʂo⁵⁵|ʑu³³n̩i²¹|k‘u̠²¹der²¹
ʂo²¹|hɪ̠²¹ʔn̥³³|k‘o²¹vi³³
ʂu⁵⁵by³³ny³³|xei⁵³ni³³|
ʂo⁵⁵duɯ̠²¹|do̠³³ni³³|k‘o̠²¹
çiu⁵⁵zi³³||
lu³³|ʑɭ¹³tsɪ²¹|
nɣ⁵⁵çɷ³³|tɕ‘i⁵⁵xe³³n̩i³³|
ça³³du³³|ʑɒ³³n̩i²¹|
ui³³ho³⁵sa³³|ʑɔ³³n̩i²¹|k‘u⁵⁵t‘i³³
so⁵⁵mu²¹|ʑu³³ni²¹|k‘u²¹dɛ²¹
so⁵⁵|ʑu̠³³ni²¹|k‘u̠²¹dɛ²¹
so⁵⁵t‘ie³³|dʑᴀ̠²¹ni²¹|k‘u̠²¹dɛ²¹
so⁵⁵|dʑᴀ²¹n̩i²¹|k‘u²¹dɛr²¹
fu⁵⁵ti³³||''',
398:'''k‘o̠⁵⁵dɕe²¹|dʑe³³zo³³|mi⁵⁵mə³³|mə³³də⁵⁵
|dʑe³³zo³³|vi̠⁵⁵mə⁵⁵dɣ̠⁵⁵|mə³³də⁵⁵
k‘u̠⁵⁵dɣ²¹|dʑe³³mu³³vᴀ̠⁵⁵ɣᴀ̠²¹|ŋo⁵⁵mɒ³³de̠⁵⁵|mɣ³³dɒ⁵⁵
|dʑɪ³³mo³³|me̠³³me²¹|me³³do³³
|dʑie³³|mə⁵⁵mə³³|mə⁵⁵du³³
|dʑɣ³³||me²¹do³³
k‘o⁵⁵|dʑi²¹na̠²¹|mi̠³³to⁵⁵|
ko²¹bu²¹lɒ⁵⁵|dʑɪ²¹mu⁵⁵|ɬɛ²¹mu²¹tu⁵⁵|mɛ³³do²¹
çɪ³³sui²¹³|dʑɪ³³mo³³|ɬæ⁴⁴mu⁴⁴tu⁵⁵|mæ⁴⁴do³³
k‘u̠²¹t‘ɯ²²|dʑi²¹mo²¹|mi²²ŋᴀ²¹|mɛ³³do²¹
tsᴀ³³k‘u²¹|dʑɪ²¹mu²¹|muɯ̠⁵⁵tuɯ̠⁵⁵|mɛ³³do²¹
k‘u⁵⁵zo¹³|dze¹³ni³³|mi¹³miᴀ¹³|mᴀ³³dɣ³³
k‘o⁴⁴da²¹|dʑi⁴⁴zɒ⁴⁴|bi̠³³to⁵⁵ne⁴⁴|mɪ³³buɯ³³
|||mɛ¹³ʑu¹³
k‘u̠²¹ɡᴀ²¹|dʑe³³n̩i³³mo³³|mi⁵⁵mer³³|mer⁵⁵dᴀ³⁴
k‘o²¹ʔlo²¹|ɑ⁵⁵dʑi²¹|k‘u̠⁵⁵di²¹ɑ⁵⁵to²¹bɑ⁵⁵|ʔmi⁵⁵m̩²¹
|ᴀ³³dʑi²¹||
k‘o²¹ɡɑ²¹|dʑɪ²¹|ɑ²¹to⁵⁵|mi̠³³dɑ²¹
|dʐu̠²¹k‘ᴀ³³|sɪ̠³³ts‘i⁵⁵ᴀ⁵⁵to²¹by⁵⁵|
|dʑɭ²¹k‘a³³|a⁵⁵to²¹mia²¹|
|dʑɭ²¹ʑʌ³³|n̩i³³mo³³tɔ⁵⁵|
|dʑɣ²¹mo²¹|lo³³ɣa³³mɒ²¹to⁵⁵|mi⁴⁴dɣ³³
|dʑɣ²¹mo²¹|mu³⁵tɕ‘i³³|mi³³di³³
ku²¹ɡᴀ²¹|dʑe³³mo³³|ne̠²¹si³³|mɛ⁵⁵dᴀ³³
k‘u̠²¹mᴀ²¹dɛ²¹|dʑe³³ɣo³³|mɛ⁵⁵mɛ³³do²¹|mɛ⁵⁵dᴀ³³
k‘u̠²¹|dʑe³³dzo²¹|mi⁵⁵mɛ³³|mɛ⁵⁵dᴀ³³
k‘u̠²¹ɡɒ²¹|tçe³³n̩i³³|mi⁵⁵mer³³|mer⁵⁵dᴀ³³
|ɑ⁵⁵dʑi²¹|a⁵⁵to²¹|''',
399:'''ku³³te³³ku²¹|pe³³tɕi³³mi³³|lɔ²¹xɔ²¹tʂɭ³³ 禄劝县|禄劝彝语：ku³³te³³xɣ²¹
ku³³te³³ku²¹||lɔ²¹nd‘ɛ³³ 武定县|凉山彝语：ɡo²¹ɣo³³xɣ²¹
ku³³te³³ku³³|||南部彝语：lo²¹do²¹xɣ²¹
dzi³³ti³³ku³³|||
|||
ʑi³³ti⁵⁵ɡu²¹|||
k‘ɑ²¹|||
qo⁵⁵zɒ²¹|ɣu⁵⁵mu²¹tʂo²¹ɭu̠²¹||
duɯ̠²¹suɯ³³kə̠²¹|nei⁴⁴t‘ei⁴⁴mɪ⁴⁴||
do²¹si²¹ku³³|||
ko²²xo²²mɪ³³||华宁县 nɣ²¹tsɣ²¹|
|||
k‘ui³³mɪ²¹|||
k‘ui¹³mɛ²¹|||
ɡo²¹ɣo³³k‘e²¹||新平县 p‘ɛ²¹die²¹|
ku̠³³lu̠²¹mi⁵⁵|||
|||
|||
|||
k‘un²¹min²¹|||
dʑi²¹dɣ³³|||
ko³³mi²¹|||
ɡo²¹ɣo³³|||
ku²¹ɣo³³|nᴀ⁵⁵t‘e⁵⁵|个旧市 ko²¹tçe²¹|
ku²¹ɣo³³|nᴀ⁵⁵t‘ie⁵⁵mie⁵⁵|石屏县 ɡuɯ²¹ɬɛ²¹|
ko²¹ɣo³³|nᴀ⁵⁵t‘e⁵⁵||
ɡo²¹ɣo³³||玉溪市 n̩i²¹die²¹tsɣ²¹|
|||'''}
with Path('data/ocr/C373_376_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for p,t in P.items():
  rows=t.splitlines();assert len(rows)==28,(p,len(rows))
  for i,l in enumerate(rows,1):
   a=l.split('|');assert len(a)==(3 if p==397 else 4),(p,i,a)
   w.writerow([p,f'{i:02}',*a,*(['']*(4-len(a)))])
