# coding: utf-8
import csv
from pathlib import Path
text='''dʑi³³ʔu⁵⁵lu³³；dʑi³³ko³³|n̠e̠⁵⁵ʔu⁵⁵lu³³|ko³³ts̠ə²¹|ko³³k‘u²¹
dʑi³³ko³³|ʔu⁵⁵lu³³||ko³³kə²¹
lo³³ko³³|||
dʑi³³bɣ⁵⁵|ʔo³³lo⁵⁵||
gi³³ts̠‘ə⁵⁵|bu̠ɪ¹³ts̠‘ə̠²¹|xɔ²¹ndʐ‘ə³³|
dʑi³³bu⁵⁵|p‘ie²¹ko³³||
||ku³³ts̠‘a̠²¹|
dʑi̠²¹bɣ²¹|o⁵⁵lo³³|qo²¹ts̠‘ε²¹|q‘ɣ²¹tu²¹
lu⁴⁴ku⁴⁴|ᴀ⁴⁴lo̠²¹|ko³³ts̠‘æ̠²¹|ʑɪ̠²¹vᴀ³³no³³duɪ²²
dʑi²¹bo³³|ᴀ³³lo⁵⁵|ko³³ts̠‘ε̠²¹|xuɪ³³ts̠‘ᴀ⁴⁴huɪ⁵⁵to²²
dʑi²¹buɪ²²|lo⁵⁵buɪ²²|zu̠⁵⁵gu̠ɪ²²|lᴀ²¹vɪ³³nuɪ⁵⁵do²²
|||xu⁵⁵bu̠²¹t‘ɔ²¹
dʑi⁴⁴bɷ³³|ʔɔ⁵⁵lu⁵⁵ɑu⁴⁴|ko⁵⁵ts‘a⁴⁴|ʔɔ⁵⁵lu⁵⁵gu³³
|||tɕo¹³tɑŋ⁵³
dzɪ³³lo²¹ko³³|ʔᴀ⁵⁵lo̠²¹|lũe²¹ko³³|gə³³ts̠‘ᴀ²¹pie⁵⁵
ɑ⁵⁵çy²¹|ɑ⁵⁵lu̠²¹||ɑ⁵⁵lu̠²¹ti⁵⁵k‘u̠³³
ᴀ³³çy²¹|||
dʑɪ²¹gu³³|ni⁵⁵xɑ²¹ɑ⁵⁵lu²¹||ɑ⁵⁵lu²¹ku³³
dzə²¹ɑ⁵⁵lu̠²¹|nie²¹ɑ⁵⁵lu̠²¹||xuɪ⁵⁵ni³³
xuɪ⁵⁵ts̠‘uɑ⁵⁵||ko³³ts̠‘aŋ²¹tsɪ³³|ko³³tian⁵⁵
dɣ⁵⁵mɣ³³|lo³³kɷ³³tsɪ⁵³|ts̠‘ᴀ³³kɷ³³|ɑ⁵⁵lo³³dɷ³³nɣ⁵⁵
dzɪ³³lo²¹ko³³||kɔ³³ts̠‘ɔ²¹|ta³³k‘u²¹
dʑz³³lo³³ko³³|o⁵⁵lo³³|dʑz³³p‘i²¹|hi³³dʑi³³o³³k‘u²¹
dʑi³³bɣ²¹|ᴀ³³lo²¹|ko⁵⁵ts‘a³³|çe̠²¹dzu̠²¹
dʑi³³bɣ²¹|ᴀ⁵⁵lo̠²¹|çe²¹bᴀ̠³³mo²¹|çi³³tɕ‘ε²¹vᴀ³³
dʑi³³bɣ²¹|ᴀ⁵⁵lo̠²¹|çie²¹bε̠²¹|çie²¹ts‘ε²¹nᴀ³³
tɕi³³bɣ²¹|ᴀ⁵⁵lo̠²¹|kɣ³³ts‘er²¹|nᴀ²¹do²¹
ɑ⁵⁵çy²¹|ɑ⁵⁵lu²¹||ko³³tɕ‘ɣu³³'''
with Path('data/ocr/C333_336_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,l in enumerate(text.splitlines(),1):w.writerow([358,f'{r:02}']+l.split('|'))
