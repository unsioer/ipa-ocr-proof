# coding: utf-8
import csv
from pathlib import Path
text='''fo⁵⁵mo̠²¹|fo⁵⁵lɔ³³|fo⁵⁵gu²¹|fo⁵⁵tɕε³³
fᴀ⁵⁵mo̠²¹|fᴀ⁵⁵mo̠²¹ɣo̠³³|fᴀ⁵⁵mo̠²¹zo³³|fᴀ⁵⁵tɕε³³
fu⁵⁵mo̠²¹|fu⁵⁵lɔ³³|fu⁵⁵gu²¹|fᴀ̠⁵⁵ts̠o³³
xu³³ṃ⁵⁵|xu³³ṃ⁵⁵ɣε³³|xu³³ṃ⁵⁵zu³³|xu³³tɕi³³
xu⁵⁵mu²¹|xu⁵⁵mu²¹pə²¹|xu⁵⁵mu²¹zu³³|xu⁵⁵kə⁵⁵
fo³³mo⁵⁵|fo³³mo⁵⁵|fo³³bɑ⁵⁵|fo³³tɕi³³
vɔ̠³³mɔ³³|vɔ̠³³mɔ³³|vɔ̠³³mɔ³³za̠²¹|vɔ̠³³tɕi̠³³
fɔ³³mɑ³³|fɔ³³ʑε²¹mɑ³³|fɔ³³mɑ³³zɔ²¹|fɔ³³k‘ɔ²¹mɑ³³
xo⁵⁵mo̠²¹|xo⁵⁵mo̠³³du̠ɪ²¹|xu⁴⁴gə³³|xu⁴⁴tɕɪ⁴⁴
o³³mo³³|o³³mo³³bi²¹tᴀ̠²¹mo³³|o³³mo³³ᴀ̠³³tsi̠⁵⁵zo̠²¹|o³³tɕi³³
ɣo³³mo²²|ɣo³³mo²²ɣε²¹mo²²|ɣo³³dε²¹|ɣo³³tɕɪ³³
vo³³mo̠²¹|vo³³mo̠²¹ʑi³⁴|vo³³mo̠²¹zo¹³|vo³³tɕ‘i¹³
vɔ³³mɔ³³|vɔ³³mɔ³³de²¹mɔ³³|vɔ³³mɔ³³ke⁵⁵|vɔ³³tɕi³³
pɔ¹³|pɔ¹³vɑŋ⁴⁴|k‘ɔ¹³pɔ¹³|gaŋ²¹ʑi¹³
xo⁵⁵der³³|xo⁵⁵mo²¹|xo⁵⁵der³³zo̠³³|xo⁵⁵tɕε⁵⁵
ʔvɑ⁵⁵mɑ³³|dʑi⁵⁵dzɪ̠³³ʔvɑ⁵⁵mɑ³³|lɪ̠²¹ʔvɑ⁵⁵mɑ³³|ʔvɑ⁵⁵guɪ⁵⁵
lei⁵⁵ʔõ³³|lei⁵⁵ʔõ³³mo³³|lei⁵⁵ʔõ³³zo̠²¹|ʔõ¹³ku³³
o̠³³mo³³|dʑi³³tɕε̠³³o̠³³mo³³|o̠³³mo³³zo²¹|o³³tɕi̠³³
ʔõ⁵⁵mu³³|ʔõ⁵⁵mu³³uɑ²¹|ʔõ⁵⁵mu³³ʔiɑ⁵⁵|ʔõ⁵⁵tɕi⁵⁵
ʔõ⁵⁵mu³³|ʔõ⁵⁵mu³³ɣuo²¹|ʔõ⁵⁵mu³³ʔiɑ⁵⁵|ʔũ⁵⁵tɕε⁵⁵
ɑ⁵⁵|ɑ⁵⁵mɷ³³|ɑ³³zɑ³³|ɑ⁵⁵tɕi³³
a³³gu⁴⁴|a³³gu⁴⁴mo²¹|a³³gu²²zɣ³³|a³³tɕi³³
a³³gu̠⁵⁵|a³³gu̠⁵⁵a³³zɪ̠³³|a³³gu⁵⁵ε⁵⁵tsɪ̠³³|a³³tɕi³³
|xɣ̠²¹t‘e²¹|xo⁵⁵mo²¹|xo²¹tɕε⁵⁵
|xo⁵⁵mo²¹|xo⁵⁵dε³³|xo⁵⁵tɕε⁵⁵
|xo⁵⁵mo²¹|xo⁵⁵zo̠³³|xo⁵⁵tɕie⁵⁵
|xo⁵⁵mo²¹|xo⁵⁵der³³|xo⁵⁵tɕε⁵⁵
|hɑ⁵⁵lɣ²¹mɑ⁵⁵mɑ³³|dzɑ⁵⁵pi⁵⁵mɑ⁵⁵mɑ³³|mɑ⁵⁵kuɪ⁵⁵'''
with Path('data/ocr/C325_328_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,l in enumerate(text.splitlines(),1):w.writerow([350,f'{r:02}']+l.split('|'))
