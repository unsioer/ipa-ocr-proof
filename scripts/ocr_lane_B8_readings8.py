# coding: utf-8
import csv
from pathlib import Path
text='''lᴀ̠⁵⁵nɔ³³|kɣ²¹bɣ²¹|kɣ²¹bɣ²¹ɬu²¹
lᴀ̠⁵⁵nɔ³³|kɣ²¹bɣ²¹|kɣ²¹bɣ²¹ɬu²¹
lᴀ̠⁵⁵nɔ³³|ko²¹bε²¹|
|ko²¹tso⁵⁵|
la̠¹³nu³³|tə¹³ɦə²¹|tə³³ɦə²¹ɬɔ²¹
lɑ¹³nɣ²¹du³³|ko³³bu⁵⁵|ko³³bu⁵⁵du¹³
|kɔ³³buɪ⁵⁵|kɔ³³buɪ⁵⁵ne⁵¹s̠ə̠²¹
no⁵⁵tu²¹|kɔ³³bɣ²¹|kɔ³³q‘ɯ²¹
lᴀ⁵⁵no³³tuɪ⁴⁴|ko³³tso̠²¹|ko⁴⁴tso̠²¹duɪ³³
nuɪ⁵⁵t‘i²²|ko³³bo³³|ko³³bo³³ne̠³³bᴀ⁵⁵
lᴀ̠²¹vɪ³³no⁵⁵|ko³³buɪ²²|ko³³buɪ²²n̠ɪ³³
|tsɔ¹³|tsɔ¹³dɣ³³
la⁴⁴nuɪ⁵⁵t‘ɯ²¹|ʔɔ⁵⁵lu⁵⁵mɔ³³|ʔa⁵⁵tɕ‘e²¹duɪ⁴⁴
lɔ⁴⁴ti⁴⁴|so²¹|so²¹tsu²¹
|ko⁵⁵to²¹|
|lu⁵⁵tso²¹|lu⁵⁵tso²¹k‘u̠⁵⁵du̠⁵⁵
ti⁵⁵s̠oŋ²¹pu⁵⁵|lu¹³tsu⁵⁵|lu³³tsu⁵⁵k‘ε²¹
nɑ⁵⁵ts̠‘ε²¹du³³|lo̠³³tso²¹|ε̠²¹ts̠‘ε³³ti³³gε³³
lᴀ̠²¹ts‘o³³ni³³|lu⁵⁵tsu²¹|
pau³³s̠əu²¹pu̠⁵⁵|lu⁵⁵tsu²¹|lu⁵⁵tsu²¹k‘a³³k‘ə²¹
lɑ³³nɑ³³|kɑ³³|ɑ³³lv̠³³tɑ³³k‘v̠²¹
li⁵⁵ni⁵⁵p‘a³³|kua³³di³³|kua³³di⁴⁴k‘ui³³
lo⁵⁵n̥ε²¹|ka³³di³³|ka³³di³³au³³lɪ̠³³
|ko⁵⁵tɣ²¹|çe²¹lᴀ³³du³³
|ko⁵⁵tɣ²¹|çi³³tɕ‘ε²¹to³³do²¹
|ko⁵⁵tɣ²¹|çie²¹ts‘ε²¹tε⁵⁵tɣ²¹
|ko⁵⁵do²¹|çi²¹ts‘er²¹ter²¹do²¹
|lu⁵⁵tso²¹|'''
with Path('data/ocr/C333_336_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,l in enumerate(text.splitlines(),1):w.writerow([359,f'{r:02}']+l.split('|')+[''])
