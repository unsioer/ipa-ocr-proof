# coding: utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_B6_readings2.py');s=p.read_text(encoding='utf-8');s=s.replace('with P.open',"rows[273]="+repr('''ᴀ⁵⁵n̥e²¹zo³³；ᴀ⁵⁵n̥i²¹zo³³|vi̠⁵⁵mu³³n̥o²¹mɔ⁵⁵|ᴀ⁵⁵n̥e²¹zo³³
n̥i²¹mᴀ⁵⁵|vi̠⁵⁵mo̠³³n̥e²¹mᴀ⁵⁵|n̥i²¹mᴀ⁵⁵
ᴀ⁵⁵k‘ᴀ³³|vi̠⁵⁵mu²¹n̥ɒ²¹k‘ᴀ³³|ᴀ⁵⁵k‘ᴀ³³
ko³³lo³³|vi̠²¹n̥ε²¹|ni⁵⁵ni⁵⁵
ko⁵⁵zu³³|ʔa²¹mæ³³ni²¹nɔ⁵⁵|ni²¹nɔ⁵⁵
n̥e²¹bɑ³³或mo²¹tɪ³⁴bɑ⁵⁵|mo²¹k‘ɣ³³mo³³tɪ¹³|mo²¹k‘ɣ³³bɑ⁵⁵
nie³³k‘a⁵¹|tʂ‘u̠³³fə³³n³³|nie³³mɒ³³
p‘ɒ²¹mu²¹|vɪ²¹nε̠²¹mu²¹nɣ⁵⁵|nɣ⁵⁵mɑ³³
n̥ɪ²¹k‘ᴀ³³|mo̠²¹nei⁵⁵|nei⁵⁵nei⁵⁵
kuɯ³³vu³³|ni²¹tɕ‘e̠³³nuɯ⁵⁵mo³³zo²¹|kuɯ³³ni³³
ᴀ⁵⁵zo²¹|ᴀ³³niᴀ⁵⁵zo²¹|ᴀ⁵⁵zo²¹
ni̠³³mo¹³|ni̠³³mɒ¹³nε³³ni̠³³|ni̠³³mo̠²¹
nɒ⁵⁵|p‘ɒ⁴⁴mu²¹ne³⁵mɒ³³|nɒ⁵⁵
lu⁴⁴|ta²¹tɕo⁴⁴vei²¹lu⁴⁴|lu⁴⁴
ner²¹tɕ‘e³³|ᴀ⁵⁵vi̠²¹ne²¹mo²¹|ner²¹mo²¹
p‘ɑ²¹m̠⁵⁵|p‘ɑ²¹m̠⁵⁵ʔny²¹mɑ²¹|ʔny²¹mɑ³³
nε³³zo²¹|nε³³zo²¹nε¹³mo³³|nε³³mo³³
ɑ³³vu̠³³dɪ³³|ʑi̠²¹zo²¹nε³³zo²¹|nə⁵⁵mo³³
n̥ɑ⁵⁵zu²¹||n̥ɑ⁵⁵mu³³
n̥ɑ⁵⁵zu²¹|n̥ɑ⁵⁵zu²¹n̥ɑ⁵⁵mu³³|n̥ɑ⁵⁵mu³³
n̥ɑ²¹zɑ³³|n̥i²¹sɑ³³ʂæ³³|n̥ʌ²¹mɑ³³
ma²¹tsɪ̠⁵⁵|ma²¹tsɪ̠⁵⁵ni²²mo²²|ni²¹mo²¹
mạ²¹tsɪ⁵⁵|mạ²¹tsɪ⁵⁵nị²¹mo²¹|nị²¹mo²¹
ᴀ⁵⁵nu³³|ᴀ⁵⁵tɕe³³ᴀ⁵⁵nu³³|ᴀ⁵⁵nu³³
kɣ⁵⁵ɣɯ⁵⁵|ʔe⁵⁵vi³³ʔe⁵⁵lε²¹|kɣ⁵⁵n̥i⁵⁵
nε²¹tɕ‘ie³³|ʔe⁵⁵vi³³ʔe⁵⁵lε²¹|ni²¹n̥e⁵⁵mo²¹
nεr²¹tsᴀ³³|ɪ⁵⁵vi²¹nεr²¹mo²¹|nεr²¹mo²¹
nᴇ⁵⁵zɑ²¹|p‘ɑ²¹ṃ⁵⁵n̥ɣ²¹ɑŋ³³|nᴇ⁵⁵ɑŋ³³''')+'\nwith P.open');p.write_text(s,encoding='utf-8')
