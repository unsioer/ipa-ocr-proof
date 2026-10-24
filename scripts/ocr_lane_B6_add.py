# coding: utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_B6_readings.py')
s=p.read_text(encoding='utf-8');s=s.replace("with P.open",'''rows[261]='''+repr('''ᴀ⁵⁵de³³tɕo⁵⁵|ᴀ⁵⁵de³³tɕi³³|ᴀ⁵⁵me³³ɣo³³
ʔᴀ³³bᴀ³³tɕo⁵⁵|ʔᴀ³³bᴀ³³tɕi³³|ʔᴀ³³mᴀ⁵⁵
ᴀ⁵⁵tʂo⁵⁵|ᴀ⁵⁵tɕe²¹|tᴀ⁵⁵mo³³
ʔɑ²²mo³³tɕo²¹|ʔɑ³³mo³³ɬi³³|m̠⁵⁵m̠²¹
ʔa⁵⁵mɔ⁵⁵||ʔa³³mɔ⁵⁵
ɑ²¹bɑ³³tɕu⁵⁵|ɑ²¹bɑ³³dʑi¹³|ɑ²¹ma³³ɣe³³
ʔa³³p‘a̠²¹ʔə²¹|p‘a̠²¹ʔə²¹|ʔa̠³³mu³³
ɪ³³bɒ²¹ɬɪ³³|ɪ³³bɒ²¹kɒ⁵⁵|ᴀ⁵⁵p‘ɪ²¹ʑε²¹ma³³
tᴀ̠²¹³tei³³ɬɪ³³|tᴀ̠²¹³tei³³dʑæ⁵⁵|tᴀ²¹³mo³³
ᴀ⁵⁵bᴀ²¹li̠³³zo²¹|ᴀ⁵⁵bᴀ²¹tʂo⁵⁵zo²¹|ᴀ⁵⁵mo³³bi²¹tᴀ̠⁵⁵
ᴀ³³li³³|ᴀ³³dʑᴀ̠²²|ᴀ³³mo²²pᴀ²²du²¹
mɒ¹³le¹³|mɒ¹³dzᴀ̠⁵⁵|mɒ¹³
ʔɒ⁵⁵bɒ²²ʑ⁴⁴|ʔɒ⁵⁵bɒ²²ʑi⁴⁴|ʔɒ⁵⁵mɒ³³ʑi²²
i̠⁴⁴ni⁴⁴a⁴⁴p‘ɔ⁴⁴|i̠⁴⁴soŋ¹³a⁴⁴p‘ɔ⁴⁴|ki¹³mɔ⁴⁴
tᴀ⁵⁵tie³³ɬi³³|tᴀ⁵⁵tie³³dʑε²¹|tᴀ⁵⁵mo³³
tɑ⁵⁵ti³³|tɑ⁵⁵ti³³|tɑ⁵⁵ma³³
ε⁵⁵tᴀ⁵⁵ti³³|sᴀn³³tᴀ⁵⁵ti³³|tᴀ⁵⁵mo³³
ɑ²¹bo²¹vε⁵⁵vε²¹a³³li³³p‘o²¹|ɑ²¹bo²¹vε⁵⁵vε²¹a³³bɑ̠³³p‘o⁵³|ɑ²¹mo³³vε⁵⁵vε²¹
||
||ɑ⁵⁵ɣuɑ²¹
tɑ⁵⁵tɑ³³||
a³³ka⁵⁵|a³³n̥o⁴⁴|mo²¹zɪ³³
a³³ka⁵⁵|a³⁵n̥o³⁵|mo²¹nɨi³³
ᴀ⁵⁵ɬi⁵⁵|ᴀ³³dʑa̠²¹|tᴀ³³mo⁵⁵
ɣɣ⁵⁵tie³³|sᴀ³³tie³³|tᴀ⁵⁵mo²¹
tᴀ⁵⁵te³³ɬi̠³³|tᴀ⁵⁵te³³dzε²¹|tᴀ⁵⁵mo³³
ʔᴀ⁵⁵tie³³ɣer³³|ʔᴀ⁵⁵tie³³ɣer³³|tᴀ⁵⁵mo³³
ᴇ⁵⁵tɑ⁵⁵ti³³||tɑ⁵⁵ma³³''')+"\nwith P.open")
s=s.replace("['pdf_page','row','values']","['pdf_page','dialect_id','c1','c2','c3','c4']").replace("[p,r,*line.split('|')]","[p,f'{r:02}',*(line.split('|')+['']*(4-len(line.split('|'))))]")
p.write_text(s,encoding='utf-8')
