# coding: utf-8
import csv
from pathlib import Path
text='''fo⁵⁵tɕε³³nᴀ²¹ɣu³³|vɔ³³tɕɑ²¹ 或 fo⁵⁵tɕε³³nᴀ²¹n̠d̠u³³|lᴀ̠⁵⁵tɕo³³；s̠ə⁵⁵tɕo³³
fᴀ⁵⁵tɕε³³zo³³|fᴀ⁵⁵tɕε³³mo̠²¹|s̠ə⁵⁵tɕo³³
fu⁵⁵tɕε³³nu⁵⁵|fu⁵⁵tɕε³³sᴀ̠²¹|s̠ə⁵⁵ts̠o³³
s̠ɪ⁵⁵kε³³|xu³³kε³³|ts‘ɪ̠³³ts‘ɪ̠⁵⁵
xu⁵⁵kə⁵⁵si²¹|xu⁵⁵kə⁵⁵na²¹də⁵⁵|tsi⁵⁵kə⁵⁵
fo³³tɕi³³nɑ³³ts‘e¹³|fo³³tɕi³³nɑ³³d̠e³³|s̠u²¹du²¹
vɔ³³tɕi³³mu⁵¹za̠²¹|vɔ̠³³k‘a⁵⁵|
fɔ³³kɪ²¹mɑ³³|fɔ³³kɪ²¹zɔ²¹|s̠o³³ts̠i³³
xu²²tɕɪ²²dzei²²|xu²²tɕɪ²²tɕᴀ³³|s̠ᴀo³³tɕɪ³³
o³³tɕi³³tsi²²zo²¹|o³³ts̠‘o²¹|s̠u³³tɕi³³
ɣo³³tɕɪ³³s̠i⁵⁵s̠i²¹|ɣo³³tɕɪ³³dε²²s̠i²¹|ko⁵⁵k‘u²²
vo³³tɕ‘i̠³³tɕi¹³|vo³³tɕ‘i̠³³tɕ‘u¹³|gɔ̠³³tɕi³³
vɔ³³tɕi³³zɔ⁴⁴|vɔ³³tɕi³³tsɔ⁵⁵ɔ⁴⁴|sɔ⁴⁴tɕi⁴⁴
gaŋ²¹ʑi¹³ʔdε³⁴|gaŋ²¹ʑi¹³s̠ɔ²¹|
xo⁵⁵tɕε⁵⁵ɕi⁵⁵|xo⁵⁵ker⁵⁵|ts̠o⁵⁵k‘u³³
ʔvɑ⁵⁵guɪ⁵⁵dzɪ⁵⁵|ʔvɑ⁵⁵guɪ⁵⁵tɕɪ³³|lɑ²¹kɑ⁵⁵
ʔõ³³kuɪ³³dzɪ³³|ʔõ³³kuɪ³³tɕi⁵⁵|ko⁵⁵p‘ε¹³
o³³tɕɪ³³dzi³³|o³³tɕɪ³³tɕε³³|s̠ɑ³³tɕɪ³³
ʔõ⁵⁵tɕi⁵⁵dzɪ⁵⁵|ʔõ⁵⁵tɕi⁵⁵tɕᴀ³³|
ʔu⁵⁵tɕε⁵⁵dzɪ⁵⁵|ʔu⁵⁵tɕε⁵⁵tɕɑ³³|s̠au³³tɕi³³
ɑ⁵⁵tɕi³³nɣ⁵³|ɑ⁵⁵tɕɪ⁵⁵se³³|bᴀ³³ts̠‘ɪ²¹
a³³tɕi³³sɪ⁵⁵|a³³tɕi³³n̠ε³³dzɪ̠³³|
a³³tɕi³³sɪ⁵⁵|a³³tɕi³³xuɪ³³|bo²¹sɪ³³
xo²¹tɕε⁵⁵ɕi⁵⁵||tso⁵⁵k‘u³³
xo⁵⁵tɕε⁵⁵dʑi⁵⁵||tso⁵⁵k‘u³³ko⁵⁵k‘u³³
xo⁵⁵tɕie⁵⁵ɕi⁵⁵||ts̠o⁵⁵k‘u⁵⁵
xo⁵⁵tɕε⁵⁵tɕi⁵⁵||tso⁵⁵k‘u⁵⁵
mɑ⁵⁵kuɪ⁵⁵tsɪ⁵⁵||ku⁵⁵p‘i²¹'''
with Path('data/ocr/C325_328_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,l in enumerate(text.splitlines(),1):w.writerow([351,f'{r:02}']+l.split('|')+[''])
