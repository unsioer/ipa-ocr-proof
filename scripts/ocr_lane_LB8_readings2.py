# -*- coding: utf-8 -*-
from pathlib import Path
import csv
b='D546_549'
s={569:'''pᴀ²¹t‘i̠²¹|ʔo³³ti̠⁵⁵li̠⁵⁵tso̠²¹pe³³|nɯ̠³³
t‘i̠²¹|ku̠²¹mu⁵⁵p‘ə̠²¹|nɯ̠³³
t‘i̠²¹|ku³³ti̠⁵⁵li̠⁵⁵tsu̠²¹|
pi̠³³||nɯ³³
pi̠³³|ku⁵⁵li⁵⁵lə²¹|nɯ⁵⁵
t‘ɪ³³||nu⁵⁵
t‘io⁵¹|tʂ‘o̠²¹pa⁵⁵li̠³³|fu̠²¹
dʑi²¹|tʂ‘i²¹bɒ³³|tʂi²¹
pɪ³³|dzu³³|ɣei̠²¹³
tsi̠³³|o⁵⁵dɯ³³tε²²|no⁵⁵ 或 nɯ³³
tε³³|kuᴀ³³tɪ⁵⁵lᴀ²¹tɪ⁵⁵fᴀ²²|no⁵⁵ 或 xo⁵⁵
tsε¹³|i⁵⁵mi³³t‘ε̠²¹pɣ⁵⁵|ho³³zo¹³tɣ³³dʑi¹³
ta²¹le³⁵tɕi⁵⁵|za²¹mɒ³³ʔɪ̠⁵⁵tu⁵⁵pe³³tu⁵⁵|t‘u⁴⁴
dzo⁵³||
t‘ie⁵⁵|ver⁵⁵ler²¹fᴀ³³|no̠²¹ 或 ber³³
pa³³ti⁵⁵|nu̠²¹ka²¹ti⁵⁵nu̠²¹ka²¹tapi⁵⁵|ʔnu̠³³ɣɑ³³
pε⁵⁵|ṃ¹³p‘ε³³p‘u⁵⁵|ɡo¹³
xɯ²¹|pi³³li̠³³ɡɑ²¹|no⁵⁵
tsu̠³³|ɑ²¹ka⁵⁵tu⁵⁵|k‘ɯ³³
pε³³||təu³³
tɕ‘ɪ⁵³k‘i³³ts‘ɔ³³||
a⁴⁴pie³³pie³³dʑ‘ɒ³³|ʔa⁴⁴lɒ³³ti³³|n̩i³³
tɕ‘ᴇ³³|li²¹li²¹bo³³|a³⁵ʑi³³n̩i³³
dʑɣ³³|ɬɯ³³|ɡu³³ɣε²¹
ᴀ⁵⁵ɡɯ³³ 或 t‘ε³³|t‘ɒ³³li⁵⁵tε⁵⁵|bε³³
t‘ε³³|pu̠³³|t‘ε̠²¹ 或 bε³³
ɡɣ³³|ɡɣ²¹dɒ²¹fᴀ³³|bεr³³
pa³³||nɑ²¹ɣɑ³³''',570:'''ʂɯ²¹ŋɡ‘ᴀ̠⁵⁵|tʂɣ⁵⁵tɕe̠²¹|dʑe̠³³tɕe̠²¹|tɕe⁵⁵
n̩i⁵⁵bə̠²¹|tʂɣ⁵⁵to̠²¹|kɔ³³tɕo̠²¹|tɕe⁵⁵
||tʂo̠²¹|tɒ⁵⁵
tɕ‘i³³tɪ²¹|nd‘ɯ²¹bɣ³³|dʑε̠³³tɕo̠²¹|ndʑ‘i⁵⁵k‘ε³³
ŋi⁵⁵ŋɡ‘a̠¹³|ɡɔ²¹|la³³|
ze⁵⁵no³³|tsɣ⁵⁵dʑi³³bu³³lie³³||ku³³t‘ɣ⁵⁵
|t‘ɯ⁵¹niə²¹|ʔə⁵¹niə²¹|ka⁵¹
tʂ‘i³³he³³mu̠²¹|ue̠²¹pe³³|pɪ²¹pe³³|qɪ⁵⁵q‘ɑ²¹
ɬæ⁴⁴ɡᴀ²¹³|vei̠²¹lõ²¹|pi̠²¹tʂ‘æ̠²¹|kə̠²¹³t‘u̠²¹
lε̠³³ʂi³³ 或 ᴀ³³lo²²ti̠²²|vε̠²¹k‘u̠²¹|dᴀ²¹fu̠³³|kε̠²¹k‘ε³³
dʑɪ²¹|vɪ²¹lo²¹|dʑε̠²²pɪ²¹|kɯ̠²¹k‘ε³³
lᴀ̠³³tsɒ³³|xu̠³³|ŋᴀ¹³|kɣ̠²¹xo³³
ʔε³³kɯ⁵⁵mɒ³³ɡa³⁵|ɣo²¹k‘o⁴⁴|ɣo³³na⁵⁵|kə²¹tɕ‘i⁴⁴
||ta³³di²¹ni³³|bi¹³bi⁴⁴
xie³³bε̠³³|p‘ə²¹tʂ‘u³³||və⁵⁵k‘ᴀ²¹
dʑi²¹ku²¹de²¹||ta³³di²¹ni³³|
kᴀ²¹dε¹³|ts‘ɪ⁵⁵loŋ³³|p‘in³³loŋ³³|kε³³tu̠³³
ni⁵⁵ɡa̠²¹|vɑ̠⁵⁵nε²¹|vɑ̠³³le̠²¹|tɕɪ⁵⁵bi²¹
|||tɑ²¹p‘iɑ²¹ʑi⁵⁵
xu²¹ta²¹|ui²¹loŋ²¹|xo¹³loŋ²¹|kə¹³k‘ε³³
tʂ‘ɪ³³ti̠⁵⁵|||se³³tsɪ̠³³
tʂ‘ʅ⁴⁴lɣ³³nɣ²¹|lo²¹xa³³la³³|dzɪ³³kɣ⁴⁴|b‘i³³xa³³
k‘ɯ³³si³³|ʑɣ²¹ts‘ɪ²¹ɡa³³la³³|tɕɔ³³dʑɪ³³kɣ¹³|ka⁵⁵tsɪ̠³³ti⁵⁵
ʂʅ³³ba³³|ɡo⁵⁵lo²¹|tso²¹|vɣ⁵⁵k‘ᴀ²¹
ɬε⁵⁵tie²¹|vε³³k‘u̠²¹|do²¹mε⁵⁵tso²¹|ve⁵⁵k‘ᴀ²¹
ɬε⁵⁵tie²¹|vᴀ³³k‘u̠²¹|t‘ie²¹xo³³tso̠²¹|vɣ⁵⁵k‘ᴀ²¹
xᴀ³³die²¹|vεr³³k‘u̠²¹|t‘i²¹xo³³tso̠²¹|ve⁵⁵k‘ɒ²¹
dzɑ²¹|ti³³loŋ²¹|pin²¹loŋ²¹|kᴇ¹³k‘ɑi³³''',571:'''dzə̠³³tsɯ̠⁵⁵ 或 xu⁵⁵|mb‘ə̠²¹|zɔ²¹
zɯ²¹|bə̠²¹|zɔ²¹
|mb‘ə̠²¹|zɒ²¹
ʑu²¹mi³³|mb‘ε̠³³|zo²¹
mɯ⁵⁵|mb‘ə³³|zo²¹
（mo³³k‘ə³³）mɪ³³|mbɪ³³|mbɪ³³zo²¹
nɒ̠³³|bə⁵¹|dʑo̠²¹
ʑo̠³³pe̠²¹|bɒ̠²¹|bɒ̠²¹
mɯ³³dzæ̠²¹|ʂə̠²¹³|zo̠²¹
ʑu̠³³k‘u̠²¹|bᴀ̠³³|tε³³
lo²¹|bᴀ̠²²|tɕ‘ε⁵⁵
ŋᴀ¹³|mbᴀ⁵⁵|mbᴀ⁵⁵tso̠²¹
ma⁵⁵ɡo⁴⁴ɪ²¹|bɑ²¹|ma⁴⁴ɕi³³
dza⁴⁴||zu⁴⁴
ʑu̠³³mu⁵⁵|bε̠³³|tʂo̠²¹
ʑo̠³³|ba³³|me³³
ʂu⁵⁵dzɪ⁵³|bε⁵⁵|t‘u̠³³
ʑo³³ŋə⁵⁵|ba³³|tε̠³
 dʑʅ⁵⁵tsu̠²¹|tε²¹|tʂo²¹ᴀ⁵⁵
loŋ²¹|ʂə⁵⁵|ʂə⁵⁵mɑ³³
tsɑ³³fv̠²¹|bæ³³|tʂæ³³kɔ³³
dʑʅ³³fu⁵⁵|b‘ie³³|zo²¹
dʑɪ³³fu⁵⁵|bε³³|zo²¹
zu³³k‘ε³³|ba̠³³|tso²¹
zu̠³³ts‘ɪ²¹|ba³³|zᴀ²¹
zu̠³³mu⁵⁵|bε̠³³|zᴀ²¹
zu³³mu⁵⁵|bεr³³|tso²¹
ɣu⁵⁵loŋ²¹|ba³³|mᴇ³³''',572:'''xo̠⁵⁵|bu²¹|t‘ᴀ⁵⁵tʂ‘ʅ²¹|ɡu²¹
xo̠⁵⁵|bu²¹||ɡu²¹
xo²¹|bɣ²¹|n̩o²¹o³³|ɡe̠²¹
ŋɯ²¹|ʂo̠²¹|ɦɪ‘ɪ⁵⁵tu³³|ɡɯ²¹
xo¹³|tʂ‘ɔ⁵⁵|sɔ⁵⁵ni³³|ɡɯ²¹
t‘o³³dzo³³|（t‘u²¹ts‘i³³）bi²¹|n̩y²¹ɣu³³|ɡu²¹
ʔa⁵¹|ni²¹|ma̠²¹kə³³|ma̠²¹dʑu³³
ŋε̠²¹|ʂo̠²¹|so⁵⁵ti̠²¹|qɣ̠²¹
xo²¹³|tʂ‘ᴀc⁴⁴|suᴀ̠̃¹³xu̠²¹³n̩ᴀ³³|ɡə²¹³
ka³³xo̠²¹|ᴀ²¹lu̠²¹|kɯ³³dzi²¹|kɯ²²
no³³|ʂo̠²¹|ŋɯ²²vᴀ²²|kʉ²²
|dʑe̠³³|diᴀ³³no¹³|ɡᴀ̠³³
k‘e⁴⁴le²¹|ts‘ɒ⁴⁴|dɒ²¹sa⁵⁵|ɡi²¹
vɑŋ¹³|zɑŋ⁵³||kie¹³
xo̠²¹|tʂ‘ᴀ³³|ᴀ⁵⁵ŋə²¹kᴀ³³|ɡə²¹ɣo²¹
p‘a²¹|vi³³|pe⁵⁵tɕi⁵⁵|ɣɑ⁵⁵
p‘ε⁵⁵|tʂ‘ᴀ³³||mᴀ²¹dzᴀ³³
tʂ‘ɑ³³|bɯ³³|nɪ³³ŋɑ³³|ɡɑ³³
dzɑ²¹|kuᴀ³³||ɡɯ⁵⁵
dʑʅ⁵⁵|ʂo²¹|se¹³ŋ⁵⁵ɡɑ⁵⁵|pe⁵⁵ɡɯ⁵⁵
be³³xo³³|mᴀ³³lo³³||mɣ̠³³dω³³
dzo³³|bu²¹|ts‘ie⁴⁴lie³³|sa⁵⁵
zo²¹|tʂ‘a³³|pa⁵⁵tɕ‘ɪ²¹|sa⁵⁵
xo²¹|tsa³³|ʑᴀ³³va³³|ɡɣ²¹
nɣ²¹ 或 xo̠²¹|ts‘ᴀ³³|xᴀ⁵⁵ŋɣ²¹dᴀ⁵⁵|mu²¹ɣo²¹kɣ⁵⁵
no⁵⁵|ts‘ᴀ³³|do²¹lᴀ³³|mu²¹kɣ⁵⁵
xo̠²¹|ts‘ᴀ³³|k‘ᴀ³³die²¹do³³|ɡɣ²¹xo²¹
|vi³³tʂ‘a³³|pᴇ⁵⁵zu³³ɑ³³|ɣɑ⁵⁵'''}
with Path(f'data/ocr/{b}_visual_readings.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for p,txt in s.items():
  rows=txt.splitlines();assert len(rows)==28
  for r,line in enumerate(rows,1):
   a=line.strip().split('|');w.writerow([p,f'{r:02}']+a+['']*(4-len(a)))
