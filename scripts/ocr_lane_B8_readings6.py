# coding: utf-8
import csv
from pathlib import Path
text='''su̠ɪ³³du³³ 或 mo⁵⁵su̠ɪ²¹|xə²¹ts̠‘ə³³zo³³|xə²¹ts̠‘ə³³mo̠²¹
mu⁵⁵su̠ɪ⁵⁵||
my⁵⁵sy̠²¹|xe̠²¹və̠³³zo³³|xe̠²¹və̠³³mo̠²¹
mu³³sɪ³³tɭɑ̠³³|xε³³ts̠ε²¹zu³³|xε³³ts̠ε²¹mu³³
mi⁵⁵suɪ³³da³³|xo²¹ts̠‘ə³³zu³³|xɔ²¹ts̠ə³³mu²¹
tɕ‘ɣ³³du³³|çe²¹lɑ²¹bɑ⁵⁵|çe²¹p‘u³³
gə³³s̠ɭ⁵¹|xu̠³³ts̠‘ə̠³³|xu³³ts̠‘ə³³
mɪ³³si²¹|ts̠ɔ³³ts̠‘i²¹|ts̠ɔ³³ts̠‘i²¹
muɪ³³suɪ³³tᴀ³³|çɪ̠²¹vᴀ³³|çɪ̠²¹vᴀ³³m̠²¹
mi³³si̠³³|xuɪ³³ts̠‘ᴀ²²zo²¹|xuɪ³³ts̠‘ᴀ²²mo³³
mɪ³³su̠ɪ³³|lᴀ̠²¹vɪ³³zo²¹|lᴀ̠²¹vɪ³³mo²²
çi¹³lu̠²¹|xu⁵⁵ts‘ᴀ̠²¹zo¹³|xu⁵⁵bu̠²¹ʑi¹³
sa³³po⁵⁵|ʔa⁵⁵tɕ‘e²¹na⁵⁵be³³|ʔa⁵⁵tɕ‘e²¹dɷ⁴⁴mɔ³³
ku⁴⁴kuɑ¹³|tɕo¹³mi⁴⁴|tɕo¹³du¹³
mie⁵⁵s̠ɪ³³|çe²¹ts̠‘er²¹|çe²¹ts̠‘er²¹
guɪ⁵⁵sɪ̠³³|ɑ⁵⁵ts̠‘ɑ⁵⁵|ɑ⁵⁵fu̠³³
gε¹³sɪ⁵⁵|ᴀ³³ts̠‘ε³³|ᴀ³³çy²¹
muɪ⁵⁵sɪ³³|ε̠³³tɕ‘ε³³|ɑ⁵⁵lu²¹
my⁵⁵su̠³³|xuɪ⁵⁵ts̠‘uɑ⁵⁵|xuɪ⁵⁵ts̠‘uɑ⁵⁵uɑ²¹
my⁵⁵su̠³³|xuɪ⁵⁵ts̠‘uɑ⁵⁵|xuɪ⁵⁵ts̠‘uɑ⁵⁵ɣuɑ²¹
mi²¹sɪ⁵³|ɑ⁵⁵lᴀ̠⁵³|ɑ⁵⁵lᴀ̠⁵³ɣæ³³
mu⁵⁵sɪ̠³³|ni⁵⁵dzɪ³³zɣ³³|ni⁴⁴dzɪ³³mo²¹
ʑε³³sɪ̠³³|ni³³dʑɪ³³ε⁵⁵tɔɪ̠³³|ni³³dʑi³³a³³zɪ̠³³
mi⁵⁵si³³|çe²¹lᴀ³³|dzo³³tɕe̠²¹ᴀ³³lo̠²¹
mu⁵⁵sɪ̠³³|dʑi³³lᴀ³³|çi²¹ts‘ε²¹
mie⁵⁵s̠ɭ³³|dʑi³³lᴀ³³p‘e⁵⁵|çie²¹lᴀ³³
mi⁵⁵sɪ̠³³|çe²¹ts‘er²¹|çie²¹ts‘er²¹
guɪ⁵⁵sɪ̠³³|ɑ⁵⁵tɕ‘ᴇ⁵⁵zɑ²¹|ɑ⁵⁵tɕ‘ᴇ⁵⁵ɑŋ³³'''
with Path('data/ocr/C333_336_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,l in enumerate(text.splitlines(),1):w.writerow([357,f'{r:02}']+l.split('|')+[''])
