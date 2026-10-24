# coding: utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_B6_readings2.py');s=p.read_text(encoding='utf-8');s=s.replace('with P.open',"rows[274]="+repr('''ᴀ⁵⁵n̥e²¹zo³³|zo³³ɣo³³或suɯ⁵⁵ɣɯ²¹|tɕ‘i⁵⁵mɔ⁵⁵|mɔ⁵⁵ʑo̠²¹
n̥i²¹mᴀ⁵⁵|tɕ‘i⁵⁵sə²¹|tɕ‘i⁵⁵|mᴀ⁵⁵ʑo̠²¹
ᴀ⁵⁵kᴀ³³|sʏ⁵⁵ɣɯ²¹|tɕ‘i⁵⁵|mɒ⁵⁵ʑu̠²¹
ʔɑ³³k‘ɑ³³|so̠²¹ɣɯ³³|mu²¹ɬɑ̠²¹；mæ⁵⁵|mε⁵⁵ʑu³³
pə³³lə³³|so̠¹³ɣɯ²¹|ma²¹ɬa̠³⁴；mæ⁵⁵|bə³³mæ³³
mo²¹kɣ³³bu⁵⁵或mo²¹tɪ³⁴|zu²¹ʑe²¹|tɕ‘i⁵⁵或mo²¹ɣo³³|me⁵⁵ʑe⁵⁵
nie³³mɒ³³|ʂa⁵⁵vṳ⁵⁵|k‘u̠²¹me³³le̠⁵⁵|tʂ‘u̠³³muɪ⁵⁵
nε̠²¹ke̠³³|fi³³|mε²¹|mε²¹fi³³
nei⁵⁵nei⁵⁵|zɪ³³p‘u̠²¹|mɪ̠²¹ɬᴀ⁵⁵|n̥ɪ²¹tɕ‘ær⁴⁴
kuɯ³³mo³³nᴀ³³zo²¹|ʂo³³tʂᴀ³³p‘o²¹|mᴀ²¹le̠⁵⁵|mᴀ²¹ʑu̠³³
ᴀ⁵⁵zo²¹|vu²²tɕε³³|me²¹dʑɯ²²|me²¹dʑɯ²²vu²²tɕε³³
ni̠³³mo̠²¹|zu⁵⁵tɕi̠³³|mi¹³dʑɒ̠²¹|nε⁵⁵ʑu⁵⁵
nɒ⁵⁵|ɣo²¹tɕi³³|mi⁴⁴|mi⁴⁴nɪ³³zo²¹
lu⁴⁴|ʑoŋ¹³|mi⁴⁴|mi⁴⁴ʑoŋ¹³
ner²¹mo²¹|p‘o²¹mᴀ³³|mer²¹|mer²¹ʑu̠²¹
ne⁵⁵mɑ⁵¹|ʔvṳ²¹dʑɑ⁵⁵|mɑ²¹ʔy⁵⁵|me²¹ʑo³³
nε³³mo³³|ṃ¹³dzε̠³³|k‘ɯ²¹mo³³|ni²¹p‘o³³mo³³
nε³³mo³³|dʑo̠³³k‘a̠³³|mε²¹zo²¹|mε²¹ʑo̠³³
n̥ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹|ts‘ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹ts‘ɑ⁵⁵mu³³
n̥ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹|ts‘ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹ts‘ɑ⁵⁵mu³³
n̥ʌ⁵⁵mω³³|ŋɑ²¹væ³³ts‘ɔ³³|ɑ⁵⁵ʑʌ³³mω³³|n̥i³³mɑ²¹
n̥ε³³ma⁵⁵|bu⁴⁴dzɣ³³|mu²¹ni³³|bu⁴⁴dzɣ³³mɑ²¹ni³³
n̥ε³³mɑ⁵⁵|bo³⁵dzɣ³³|çɪ²¹mo²¹|mi²¹ʑu̠³³
ᴀ⁵⁵nu³³|ɪu³³tsε⁵⁵p‘o²¹|mε²¹|mε²¹zu³³
kɣ⁵⁵ʑi³³|ʔũ³³tsε⁵⁵|mε²¹|mε²¹ʑu̠²¹
ᴀ³³kᴀ²¹|xe²¹sε²¹p‘o³³|xe²¹sε⁵⁵mε²¹ne̠²¹|mε²¹zu³³
nεr²¹mo²¹|ʔũ³³tsεr⁵⁵zo³³|mer²¹|mer²¹ʑu̠²¹
nᴇ⁵⁵ɑŋ³³|ʔu²¹dʑᴇ⁵⁵|mɑ²¹n̥ɣ⁵⁵|ʔu²¹dʑᴇ⁵⁵mɑ²¹n̥ɣ⁵⁵''')+'\nwith P.open');p.write_text(s,encoding='utf-8')
