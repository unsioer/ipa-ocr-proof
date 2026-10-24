# coding: utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_B6_readings.py');s=p.read_text(encoding='utf-8');s=s.replace('with P.open',"rows[263]="+repr('''ᴀ⁵⁵mɔ⁵⁵|ᴀ⁵⁵tɕo⁵⁵|ᴀ⁵⁵tɕi³³
ʔᴀ³³mᴀ⁵⁵|ʔᴀ²¹tɕo⁵⁵|ʔᴀ⁵⁵bᴀ³³tɕi³³
ᴀ⁵⁵n̥ɒ³³|ᴀ⁵⁵tʂo⁵⁵|ᴀ⁵⁵tɕe²¹
||
ʔa³³die³³pə²¹|ʔa³³die³³tʂo̠¹³|ʔa³³die³³kɔ̠²¹
vo²¹ɣe³³|vo²¹tɕu⁵⁵|vo²¹dʑi¹³
ʔa³³p‘a⁵⁵ɣə²¹|ʔa³³li⁵³p‘a̠²¹|ʔa³³p‘a⁵⁵p‘a̠²¹
ɪ³³pɒ²¹ʑε²¹|ᴀ³³ɬɪ²¹|ᴀ³³n̥ε⁵⁵
ᴀ⁴⁴bə²¹n̥æ⁴⁴|ᴀ⁴⁴bə²¹ɬɪ³³|ᴀ⁴⁴bə²¹læ̠²¹
ᴀ³³ɣᴀ²¹|ᴀ³³li̠³³|ᴀ³³tʂo⁵⁵
tᴀ³³ʂu̠²¹|ᴀ³³li³³|ᴀ³³dʑᴀ̠²²
bᴀ̠³³lᴀ̠²¹|bᴀ̠³³le¹³|bᴀ̠³³dzᴀ̠⁵⁵
bɒ⁴⁴bɒ⁴⁴de²¹mɒ³³|bɒ⁴⁴bɒ⁴⁴|bɒ⁴⁴bɒ⁴⁴
ke⁵³du¹³|ke⁵³ni⁴⁴p‘ɔ⁴⁴|ke⁵³soŋ¹³p‘ɔ⁴⁴
ᴀ⁵⁵ler²¹ɣer³³|ᴀ⁵⁵ler²¹ɬi³³|ᴀ⁵⁵ler²¹dʑa̠²¹
ɑ⁵⁵ʂu⁵⁵|ɑ⁵⁵ʂu⁵⁵|ɑ⁵⁵ʂu⁵⁵
ᴀ³³ʑi¹³ɣε¹³|ᴀ³³ʑi³³lei⁵⁵|ᴀ³³ʑi¹³
ɑ²¹bo²¹tε̠⁵⁵kε̠³³vε²¹|ɑ²¹bo²¹tε̠⁵⁵a³³li̠³³p‘o²¹|ɑ²¹bo²¹tε̠⁵⁵a³³bɑ̠⁵⁵p‘o²¹
ɑ⁵⁵ʔiɑ⁵⁵uɑ²¹|ɑ²¹ʔiɑ⁵⁵dʑʅ²¹|ɑ⁵⁵ʔiɑ⁵⁵bᴀ³³
||
ɑ⁵⁵ɣo³³||
a²¹bo³³|a³³dʑɪ⁵⁵|
a³³ka⁵⁵|a³³n̥o³⁵|a³⁵ɬε³³
ᴀ³³lε²¹ɬi³³|ᴀ³³lε²¹ɬi³³|ᴀ³³lε²¹dʑa̠²¹
tᴀ⁵⁵sɑ²¹|ᴀ⁵⁵su²¹ɬi³³|ᴀ⁵⁵su²¹dzᴀ²¹
ᴀ⁵⁵lε²¹ɣε³³|ᴀ⁵⁵lε²¹ɬi̠³³|ᴀ⁵⁵lε²¹dzε²¹
ᴀ⁵⁵ʑe³³|ʔεr⁵⁵ʑe³³|sᴀ³³ʑe³
ɑ⁵⁵ʂu̠⁵⁵||''')+'\nwith P.open');p.write_text(s,encoding='utf-8')
