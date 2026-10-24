# coding: utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_B6_readings.py');s=p.read_text(encoding='utf-8');s=s.replace('with P.open',"rows[262]="+repr('''ᴀ⁵⁵me³³ɣo³³|ᴀ⁵⁵me³³tɕo⁵⁵|ᴀ⁵⁵me³³tɕi³³|ᴀ⁵⁵mɔ³³；ᴀ⁵⁵n̥o³³
ʔᴀ³³ʑe³³mᴀ⁵⁵|ʔᴀ³³ʑe³³tɕo⁵⁵|ʔᴀ³³ʑe³³tɕi³³|ʔᴀ⁵⁵n̥o³³
tᴀ⁵⁵mo³³|ᴀ⁵⁵mo̠²¹tʂo⁵⁵|ᴀ⁵⁵mo̠²¹tɕe²¹|ᴀ⁵⁵n̥ɒ³³
ṃ⁵⁵ṃ²¹pu²¹|ṃ⁵⁵ṃ²¹tɕo²¹|ṃ⁵⁵ṃ²¹su²¹ɬi³³|ʔɑ²¹n̥ε³³
ʔa³³mɔ⁵⁵|ʔa³³mɔ⁵⁵||ʔa³³die³³pə²¹
ɑ²¹ma³³ɣe³³|||vo²¹mo⁵⁵
ʔa̠³³mu³³|ʔa³³mu³³|ʔa̠³³mu³³|ʔa̠³³p‘a⁵⁵
ᴀ⁵⁵p‘ɪ²¹ʑε²¹mu³³|ᴀ⁵⁵p‘ɪ²¹ɬɪ³³ma³³|ᴀ⁵⁵p‘ɪ²¹kɒ⁵⁵ma³³|ɪ³³pɒ²¹ʑε²¹
tᴀ̠²¹³mo³³ɣæ³³|tᴀ̠²¹³mo³³ɬɪ³³|tᴀ̠²¹³mo³³dʑæ⁵⁵|ᴀ⁴⁴ʑɪ³³
ᴀ³³mo⁵⁵bi²¹tᴀ̠²¹|ᴀ³³mɒ³³li̠³³|ᴀ³³mo⁵⁵tʂo⁵⁵|ᴀ³³nᴀ³³
ᴀ³³mo²²pᴀ²²du²¹|ᴀ³³mo²²li³³|ᴀ³³mo²²dʑᴀ²²|tᴀ³³ʂu̠²¹
mɒ³⁴ʑi⁵⁵|mɒ¹³le¹³|mɒ¹³dzᴀ̠⁵⁵|ᴀ³³ʑe³³
ʔɒ⁵⁵mɒ³³ʑi⁴⁴|ʔɒ⁵⁵mɒ³³ʑi⁴⁴|ʔɒ⁵⁵mɒ³³ʑi⁴⁴|bɒ⁴⁴bɒ⁴⁴
ki¹³mɔ⁴⁴du¹⁴|ki¹³mɔ⁴⁴ni⁴⁴a⁴⁴mɔ²¹|i̠⁴⁴soŋ¹³a⁴⁴mɔ²¹|ke⁵³pɔ²¹
tᴀ⁵⁵mo³³ɣer³³|tᴀ⁵⁵mo³³ɬi³³|tᴀ⁵⁵mo³³dʑε²¹|ᴀ⁵⁵ler²¹
tɑ⁵⁵ma³³|tɑ⁵⁵ma³³|tɑ⁵⁵ma³³|ɑ⁵⁵bɑ²¹或ɑ⁵⁵ʂu⁵⁵
tᴀ⁵⁵mo³³ɣε³³|ε⁵⁵tᴀ⁵⁵mo³³|sᴀn³³tᴀ⁵⁵mo³³|ᴀ³³ʑi³³
ɑ²¹mo³³vε⁵⁵vε²¹kε̠³³vε²¹|ɑ²¹mo³³vε⁵⁵vε²¹a³³li³³mo³³|ɑ²¹mo³³vε²¹a³³ba³³mo³³|ɑ²¹bo²¹tε̠⁵⁵
ɑ⁵⁵mu³³uɑ²¹|ɑ⁵⁵mu³³dʑʅ²¹||ɑ⁵⁵bu²¹ʔiɑ⁵⁵
ɑ⁵⁵ɣuɑ²¹ɣuɑ²¹si⁵⁵|||ɑ³³pu⁵⁵
tɑ³³mɑ³³|||ɑ⁵⁵ɣo⁵⁵
mo²¹zɪ³³|mɒ²¹ka⁵⁵|a²¹ɬiε²¹|p‘a⁵⁵vu³³
mo²¹ʑi³³|ma²¹ka⁵⁵|mo²¹n̥o²¹|p‘a⁵⁵vu³³
ᴀ³³mo²¹ɬi³³|ᴀ³³mo²¹dʑa̠²¹|ᴀ³³ʑe²¹|ᴀ³³lε²¹
tᴀ⁵⁵mo²¹|ᴀ⁵⁵mo²¹ɬi̠³³|ᴀ⁵⁵mo²¹dzε²¹|ᴀ⁵⁵su²¹
tᴀ⁵⁵te³³ɣε³³|tᴀ⁵⁵mo²¹ɬi̠³³|ᴀ⁵⁵mo²¹dzε²¹|ᴀ⁵⁵lε²¹
ᴀ⁵⁵mo²¹ɣer³³|ᴀ⁵⁵mo²¹ɣer³³|ᴀ⁵⁵mo²¹ɣer³³|ᴀ⁵⁵ʑe³³
tɑ⁵⁵ma³³|ᴇ⁵⁵tɑ⁵⁵ma³³||''')+'\nwith P.open');p.write_text(s,encoding='utf-8')
