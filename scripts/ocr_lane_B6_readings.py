# coding: utf-8
import csv
from pathlib import Path
P=Path('data/ocr/C237_240_visual_readings.tsv')
rows={260:'''p‘o⁵⁵mo̠²¹|ᴀ⁵⁵me³³mᴀ̠⁵⁵|ᴀ⁵⁵de³³ɣo³³|ᴀ⁵⁵de³³ɣo³³
p‘o⁵⁵mo̠²¹|ʔᴀ³³bᴀ³³mᴀ̠⁵⁵|ᴀ³³bᴀ³³ɣo³³|ʔᴀ³³bᴀ³³ɣo³³
p‘o⁵⁵mo̠²¹|ᴀ⁵⁵me²¹mɒ⁵⁵|tᴀ̠⁵⁵ti³³|tᴀ̠⁵⁵ti³³
p‘u⁵⁵mu²¹|lɑ³¹dɪ³³fe²¹|ʔɑ³³mi³³fe²¹|ʔɑ³³mo³³
ʔa⁵⁵die³³nie²¹|ʔa⁵⁵nie²¹fə²¹|ʔa³³mɔ⁵⁵|ʔa³³mɔ⁵⁵
p‘u⁵⁵mo⁵⁵|ɑ²¹ma³³mɑ¹³|ɑ²¹bɑ³³ɣe³³|ɑ²¹bɑ³³ɣe³³
p‘a̠²¹mɒ³³|mɒ³³fə³³|p‘a̠²¹ʔə²¹|p‘a̠²¹ʔə²¹
ɪ³³bɒ²¹ɪ³³ma³³|ɪ³³ma³³me⁵⁵|ɪ³³bε²¹ʑε²¹|ɪ³³bɒ²¹ʑε²¹
ᴀ⁴⁴bə²¹ᴀ⁴⁴mɪ̠²¹|ᴀ⁴⁴mɪ̠²¹mᴀ̠⁵⁵|tᴀ̠²¹³tei³³|tᴀ̠²¹³tei³³ɣæ³³
i³³bᴀ²¹i³³mo³³|ᴀ³³mo³³me̠⁵⁵|ᴀ³³bᴀ²¹bi²¹tᴀ̠²¹|ᴀ³³bᴀ²¹bi²¹tᴀ̠²¹
ᴀ³³tɪ²²ᴀ³³mo²²|ᴀ³³mo²²mɪ⁵⁵|ᴀ³³tɪ²²pᴀ²²duɯ²¹|ᴀ³³tɪ²²pᴀ²²du²¹
bᴀ̠³³me̠²¹|bᴀ̠³³mo¹³|ᴀ³³mɒ¹³|mɒ¹³ʑi¹³
p‘ɒ⁴⁴ni³³mɒ³³|mɒ³³ts‘o²¹mɒ³³|ʔɒ⁵⁵bɒ⁴⁴ʑi⁴⁴|ʔɒ⁵⁵bɒ⁴⁴ʑi⁴⁴ʔa³³de²¹mɒ³³
pɔ²¹mɔ⁴⁴|pɔ²¹tʂ‘u⁵³|ki¹³pɔ²¹|ki¹³pɔ²¹du¹³p‘o⁴⁴
ᴀ⁵⁵bᴀ³³ᴀ⁵⁵mo²¹|lᴀ²¹kᴀ̃n³³mo³³|tᴀ⁵⁵tie³³|tᴀ⁵⁵tie³³ɣer³³
ɑ⁵⁵bɑ²¹ɑ⁵⁵mɑ³³||tɑ⁵⁵ti³³|tɑ⁵⁵ti³³
ᴀ³³ti³³ᴀ³³mo³³||tᴀ⁵⁵ti³³|tᴀ⁵⁵ti³³ɣε¹³
ɑ²¹bo²¹ɑ²¹mo³³|ɑ⁵⁵mo³³|ɑ²¹bo²¹vε⁵⁵vε²¹|ɑ²¹bo²¹vε⁵⁵vε²¹kε̠³³vε²¹
ɑ⁵⁵bu²¹ɑ⁵⁵mu³³||lᴀ̠²¹pu⁵⁵|lᴀ̠²¹pu⁵⁵uɑ²¹
a³³vṳ⁵⁵a³³ma³³|kan³³ma³³|ɑ⁵⁵p‘u²¹|ɑ⁵⁵p‘u²¹ɣuɑ²¹sɪ⁵⁵
bʌ³³mʌ³³|kɑ³³tie³³|tɑ⁵⁵tɑ⁵⁵|tɑ⁵⁵tɑ⁵⁵
a⁴⁴ta³³a⁴⁴mo³³|mi⁵⁵mo²¹|a²¹bo³³zɪ³³|a²¹bo³³zɪ³³
p‘a⁵⁵mo²¹|mo²¹nɨi³³|p‘a⁵⁵vu³³|a²¹bo³³ʑi³³
ᴀ³³ba³³ᴀ³³mo²¹||tᴀ̠³³ti⁵⁵|tᴀ̠³³ti⁵⁵
p‘o²¹mo²¹|tɕ‘e³³mo³³|tᴀ⁵⁵tᴀ⁵⁵|tᴀ⁵⁵tᴀ⁵⁵
p‘o²¹mo²¹|tɕ‘e³³mo³³|tᴀ⁵⁵te³³|tᴀ⁵⁵te³³ɣε³³
ʔɪ⁵⁵pᴀ³³ʔɪ⁵⁵mo²¹||tᴀ⁵⁵tie³³|ʔᴀ⁵⁵tie³³ɣer³³
ɑ⁵⁵bɑ²¹ɑ⁵⁵ɑŋ³³||tɑ⁵⁵ti³³|tɑ⁵⁵ti³³'''}
rows[261]='ᴀ⁵⁵de³³tɕo⁵⁵|ᴀ⁵⁵de³³tɕi³³|ᴀ⁵⁵me³³ɣo³³\nʔᴀ³³bᴀ³³tɕo⁵⁵|ʔᴀ³³bᴀ³³tɕi³³|ʔᴀ³³mᴀ⁵⁵\nᴀ⁵⁵tʂo⁵⁵|ᴀ⁵⁵tɕe²¹|tᴀ⁵⁵mo³³\nʔɑ²²mo³³tɕo²¹|ʔɑ³³mo³³ɬi³³|m̠⁵⁵m̠²¹\nʔa⁵⁵mɔ⁵⁵||ʔa³³mɔ⁵⁵\nɑ²¹bɑ³³tɕu⁵⁵|ɑ²¹bɑ³³dʑi¹³|ɑ²¹ma³³ɣe³³\nʔa³³p‘a̠²¹ʔə²¹|p‘a̠²¹ʔə²¹|ʔa̠³³mu³³\nɪ³³bɒ²¹ɬɪ³³|ɪ³³bɒ²¹kɒ⁵⁵|ᴀ⁵⁵p‘ɪ²¹ʑε²¹ma³³\ntᴀ̠²¹³tei³³ɬɪ³³|tᴀ̠²¹³tei³³dʑæ⁵⁵|tᴀ²¹³mo³³\nᴀ⁵⁵bᴀ²¹li̠³³zo²¹|ᴀ⁵⁵bᴀ²¹tʂo⁵⁵zo²¹|ᴀ⁵⁵mo³³bi²¹tᴀ̠⁵⁵\nᴀ³³li³³|ᴀ³³dʑᴀ̠²²|ᴀ³³mo²²pᴀ²²du²¹\nmɒ¹³le¹³|mɒ¹³dzᴀ̠⁵⁵|mɒ¹³\nʔɒ⁵⁵bɒ²²ʑ⁴⁴|ʔɒ⁵⁵bɒ²²ʑi⁴⁴|ʔɒ⁵⁵mɒ³³ʑi²²\ni̠⁴⁴ni⁴⁴a⁴⁴p‘ɔ⁴⁴|i̠⁴⁴soŋ¹³a⁴⁴p‘ɔ⁴⁴|ki¹³mɔ⁴⁴\ntᴀ⁵⁵tie³³ɬi³³|tᴀ⁵⁵tie³³dʑε²¹|tᴀ⁵⁵mo³³\ntɑ⁵⁵ti³³|tɑ⁵⁵ti³³|tɑ⁵⁵ma³³\nε⁵⁵tᴀ⁵⁵ti³³|sᴀn³³tᴀ⁵⁵ti³³|tᴀ⁵⁵mo³³\nɑ²¹bo²¹vε⁵⁵vε²¹a³³li³³p‘o²¹|ɑ²¹bo²¹vε⁵⁵vε²¹a³³bɑ̠³³p‘o⁵³|ɑ²¹mo³³vε⁵⁵vε²¹\n||\n||ɑ⁵⁵ɣuɑ²¹\ntɑ⁵⁵tɑ³³||\na³³ka⁵⁵|a³³n̥o⁴⁴|mo²¹zɪ³³\na³³ka⁵⁵|a³⁵n̥o³⁵|mo²¹nɨi³³\nᴀ⁵⁵ɬi⁵⁵|ᴀ³³dʑa̠²¹|tᴀ³³mo⁵⁵\nɣɣ⁵⁵tie³³|sᴀ³³tie³³|tᴀ⁵⁵mo²¹\ntᴀ⁵⁵te³³ɬi̠³³|tᴀ⁵⁵te³³dzε²¹|tᴀ⁵⁵mo³³\nʔᴀ⁵⁵tie³³ɣer³³|ʔᴀ⁵⁵tie³³ɣer³³|tᴀ⁵⁵mo³³\nᴇ⁵⁵tɑ⁵⁵ti³³||tɑ⁵⁵ma³³'
rows[262]='ᴀ⁵⁵me³³ɣo³³|ᴀ⁵⁵me³³tɕo⁵⁵|ᴀ⁵⁵me³³tɕi³³|ᴀ⁵⁵mɔ³³；ᴀ⁵⁵n̥o³³\nʔᴀ³³ʑe³³mᴀ⁵⁵|ʔᴀ³³ʑe³³tɕo⁵⁵|ʔᴀ³³ʑe³³tɕi³³|ʔᴀ⁵⁵n̥o³³\ntᴀ⁵⁵mo³³|ᴀ⁵⁵mo̠²¹tʂo⁵⁵|ᴀ⁵⁵mo̠²¹tɕe²¹|ᴀ⁵⁵n̥ɒ³³\nṃ⁵⁵ṃ²¹pu²¹|ṃ⁵⁵ṃ²¹tɕo²¹|ṃ⁵⁵ṃ²¹su²¹ɬi³³|ʔɑ²¹n̥ε³³\nʔa³³mɔ⁵⁵|ʔa³³mɔ⁵⁵||ʔa³³die³³pə²¹\nɑ²¹ma³³ɣe³³|||vo²¹mo⁵⁵\nʔa̠³³mu³³|ʔa³³mu³³|ʔa̠³³mu³³|ʔa̠³³p‘a⁵⁵\nᴀ⁵⁵p‘ɪ²¹ʑε²¹mu³³|ᴀ⁵⁵p‘ɪ²¹ɬɪ³³ma³³|ᴀ⁵⁵p‘ɪ²¹kɒ⁵⁵ma³³|ɪ³³pɒ²¹ʑε²¹\ntᴀ̠²¹³mo³³ɣæ³³|tᴀ̠²¹³mo³³ɬɪ³³|tᴀ̠²¹³mo³³dʑæ⁵⁵|ᴀ⁴⁴ʑɪ³³\nᴀ³³mo⁵⁵bi²¹tᴀ̠²¹|ᴀ³³mɒ³³li̠³³|ᴀ³³mo⁵⁵tʂo⁵⁵|ᴀ³³nᴀ³³\nᴀ³³mo²²pᴀ²²du²¹|ᴀ³³mo²²li³³|ᴀ³³mo²²dʑᴀ²²|tᴀ³³ʂu̠²¹\nmɒ³⁴ʑi⁵⁵|mɒ¹³le¹³|mɒ¹³dzᴀ̠⁵⁵|ᴀ³³ʑe³³\nʔɒ⁵⁵mɒ³³ʑi⁴⁴|ʔɒ⁵⁵mɒ³³ʑi⁴⁴|ʔɒ⁵⁵mɒ³³ʑi⁴⁴|bɒ⁴⁴bɒ⁴⁴\nki¹³mɔ⁴⁴du¹⁴|ki¹³mɔ⁴⁴ni⁴⁴a⁴⁴mɔ²¹|i̠⁴⁴soŋ¹³a⁴⁴mɔ²¹|ke⁵³pɔ²¹\ntᴀ⁵⁵mo³³ɣer³³|tᴀ⁵⁵mo³³ɬi³³|tᴀ⁵⁵mo³³dʑε²¹|ᴀ⁵⁵ler²¹\ntɑ⁵⁵ma³³|tɑ⁵⁵ma³³|tɑ⁵⁵ma³³|ɑ⁵⁵bɑ²¹或ɑ⁵⁵ʂu⁵⁵\ntᴀ⁵⁵mo³³ɣε³³|ε⁵⁵tᴀ⁵⁵mo³³|sᴀn³³tᴀ⁵⁵mo³³|ᴀ³³ʑi³³\nɑ²¹mo³³vε⁵⁵vε²¹kε̠³³vε²¹|ɑ²¹mo³³vε⁵⁵vε²¹a³³li³³mo³³|ɑ²¹mo³³vε²¹a³³ba³³mo³³|ɑ²¹bo²¹tε̠⁵⁵\nɑ⁵⁵mu³³uɑ²¹|ɑ⁵⁵mu³³dʑʅ²¹||ɑ⁵⁵bu²¹ʔiɑ⁵⁵\nɑ⁵⁵ɣuɑ²¹ɣuɑ²¹si⁵⁵|||ɑ³³pu⁵⁵\ntɑ³³mɑ³³|||ɑ⁵⁵ɣo⁵⁵\nmo²¹zɪ³³|mɒ²¹ka⁵⁵|a²¹ɬiε²¹|p‘a⁵⁵vu³³\nmo²¹ʑi³³|ma²¹ka⁵⁵|mo²¹n̥o²¹|p‘a⁵⁵vu³³\nᴀ³³mo²¹ɬi³³|ᴀ³³mo²¹dʑa̠²¹|ᴀ³³ʑe²¹|ᴀ³³lε²¹\ntᴀ⁵⁵mo²¹|ᴀ⁵⁵mo²¹ɬi̠³³|ᴀ⁵⁵mo²¹dzε²¹|ᴀ⁵⁵su²¹\ntᴀ⁵⁵te³³ɣε³³|tᴀ⁵⁵mo²¹ɬi̠³³|ᴀ⁵⁵mo²¹dzε²¹|ᴀ⁵⁵lε²¹\nᴀ⁵⁵mo²¹ɣer³³|ᴀ⁵⁵mo²¹ɣer³³|ᴀ⁵⁵mo²¹ɣer³³|ᴀ⁵⁵ʑe³³\ntɑ⁵⁵ma³³|ᴇ⁵⁵tɑ⁵⁵ma³³||'
rows[263]='ᴀ⁵⁵mɔ⁵⁵|ᴀ⁵⁵tɕo⁵⁵|ᴀ⁵⁵tɕi³³\nʔᴀ³³mᴀ⁵⁵|ʔᴀ²¹tɕo⁵⁵|ʔᴀ⁵⁵bᴀ³³tɕi³³\nᴀ⁵⁵n̥ɒ³³|ᴀ⁵⁵tʂo⁵⁵|ᴀ⁵⁵tɕe²¹\n||\nʔa³³die³³pə²¹|ʔa³³die³³tʂo̠¹³|ʔa³³die³³kɔ̠²¹\nvo²¹ɣe³³|vo²¹tɕu⁵⁵|vo²¹dʑi¹³\nʔa³³p‘a⁵⁵ɣə²¹|ʔa³³li⁵³p‘a̠²¹|ʔa³³p‘a⁵⁵p‘a̠²¹\nɪ³³pɒ²¹ʑε²¹|ᴀ³³ɬɪ²¹|ᴀ³³n̥ε⁵⁵\nᴀ⁴⁴bə²¹n̥æ⁴⁴|ᴀ⁴⁴bə²¹ɬɪ³³|ᴀ⁴⁴bə²¹læ̠²¹\nᴀ³³ɣᴀ²¹|ᴀ³³li̠³³|ᴀ³³tʂo⁵⁵\ntᴀ³³ʂu̠²¹|ᴀ³³li³³|ᴀ³³dʑᴀ̠²²\nbᴀ̠³³lᴀ̠²¹|bᴀ̠³³le¹³|bᴀ̠³³dzᴀ̠⁵⁵\nbɒ⁴⁴bɒ⁴⁴de²¹mɒ³³|bɒ⁴⁴bɒ⁴⁴|bɒ⁴⁴bɒ⁴⁴\nke⁵³du¹³|ke⁵³ni⁴⁴p‘ɔ⁴⁴|ke⁵³soŋ¹³p‘ɔ⁴⁴\nᴀ⁵⁵ler²¹ɣer³³|ᴀ⁵⁵ler²¹ɬi³³|ᴀ⁵⁵ler²¹dʑa̠²¹\nɑ⁵⁵ʂu⁵⁵|ɑ⁵⁵ʂu⁵⁵|ɑ⁵⁵ʂu⁵⁵\nᴀ³³ʑi¹³ɣε¹³|ᴀ³³ʑi³³lei⁵⁵|ᴀ³³ʑi¹³\nɑ²¹bo²¹tε̠⁵⁵kε̠³³vε²¹|ɑ²¹bo²¹tε̠⁵⁵a³³li̠³³p‘o²¹|ɑ²¹bo²¹tε̠⁵⁵a³³bɑ̠⁵⁵p‘o²¹\nɑ⁵⁵ʔiɑ⁵⁵uɑ²¹|ɑ²¹ʔiɑ⁵⁵dʑʅ²¹|ɑ⁵⁵ʔiɑ⁵⁵bᴀ³³\n||\nɑ⁵⁵ɣo³³||\na²¹bo³³|a³³dʑɪ⁵⁵|\na³³ka⁵⁵|a³³n̥o³⁵|a³⁵ɬε³³\nᴀ³³lε²¹ɬi³³|ᴀ³³lε²¹ɬi³³|ᴀ³³lε²¹dʑa̠²¹\ntᴀ⁵⁵sɑ²¹|ᴀ⁵⁵su²¹ɬi³³|ᴀ⁵⁵su²¹dzᴀ²¹\nᴀ⁵⁵lε²¹ɣε³³|ᴀ⁵⁵lε²¹ɬi̠³³|ᴀ⁵⁵lε²¹dzε²¹\nᴀ⁵⁵ʑe³³|ʔεr⁵⁵ʑe³³|sᴀ³³ʑe³\nɑ⁵⁵ʂu̠⁵⁵||'
with P.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for p,s in rows.items():
  for r,line in enumerate(s.splitlines(),1):w.writerow([p,f'{r:02}',*(line.split('|')+['']*(4-len(line.split('|'))))])
