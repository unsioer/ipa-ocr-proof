# -*- coding:utf-8 -*-
from pathlib import Path
import csv
p=Path('data/ocr/D806_808_visual_readings.tsv')
a='''tʂ‘ɔ²¹|du⁵⁵bu²¹；du⁵⁵tɔ²¹|bo³³
tʂ‘ɔ²¹|bo²¹|bɔ³³
|do⁵⁵bo²¹|bɔ³³
ʂε³³ʂε⁵⁵|tʂ‘o²¹|gɯ⁵⁵
ʂə²¹tʂ‘o²¹|t‘a⁵⁵|bɔ⁵⁵
tʂo⁵⁵|tʂ‘o³³|tʂo³³
tʂ‘u³³|tʂ‘u̠³³|di³³
ʂi³³ʂi³³|du²¹mε²¹|du²¹mε²¹
ʂuə̃²¹³|mæ⁴⁴|mæ⁴⁴
ʂu̠⁵⁵zi²¹|do³³mᴀ³³|lε³³
t‘i²¹sɯ²¹ᴀ³³ 或 ε²²xε⁵⁵nε²²|do²²mε³³ᴀ³³|t‘iᴀ³³
|dᴀ̠⁵¹|dᴀ̠²¹
ga³⁵|k‘ɯ⁴⁴|k‘ɯ⁴⁴
|kie¹³|kie¹³
tʂ‘ᴀ²¹ᴀ³³|do²¹|do²¹
|bɑ⁵⁵|bɑ⁵⁵
ʂuŋ⁵⁵|(zᴀ¹³)tᴀ⁵⁵|(zᴀ¹³)tᴀ⁵⁵
tʂ‘ɑ³³|tʂ‘ɑ³³|ɑ⁵⁵
tu̠⁵⁵lu̠³³lu̠³³|tʂ‘ɑ⁵⁵|tʂ‘u²¹ɑ³³
k‘u⁵⁵tʂ‘ɑ⁵⁵tʂ‘ɑ⁵⁵|ga²¹tʂ‘ɑ⁵⁵|le⁵⁵
||ŋɑ²¹kɑ³³
tʂ‘o⁴⁴|ts‘ɿ³³kɣ⁴⁴|kɣ⁴⁴
tʂ‘o²¹|tɕ‘o³³|tɕ‘o³³
ts‘a²¹|do²¹|do²¹
ts‘ᴀ³³|do²¹|bɣ⁵⁵
ts‘ᴀ³³|do²¹|do²¹
ts‘ᴀ³³|do²¹tie²¹|do²¹ts‘ᴀ³³
|bɑ⁵⁵|k‘i⁵⁵'''
b='''mᴀ²¹bo³³|dze⁵⁵ȵi³³；ȵi³³|mᴀ²¹bo³³|mo³³
mᴀ²¹bo³³||mᴀ²¹bo³³|mo³³
|ȵi³³|mᴀ²¹bo³³|mu³³
|nε⁵⁵|nɑ²¹bu³³dʐo²¹|m̩³³
|tɕy⁵⁵|kə⁵⁵|tɕie²¹
mɑ²¹bu³³||nɑ²¹t‘i²¹mu²¹mɑ²¹bu³³|(tɕo³³tɕo³³)mu³³
kə̠³³kə̠³³|tʂe⁵⁵|kə̠³³kə̠³³|bɯ³³
mɑ²¹bɔ³³|nε⁵⁵|mɑ²¹bɔ²¹|sɔ²¹
mᴀ̃²¹bu³³|dʐə²¹|mᴀ̃²¹bu³³|mu⁴⁴
ᴀ²¹bo²¹|ne²¹|ᴀ²¹bo²¹|zo³³ 或 tḭ²¹
ᴀ²¹bo²¹|lε²²|ᴀ²¹bo²¹|nε²²
mᴀ̠²¹bo¹³||mᴀ̠²¹bo¹³|tsε̠³³
pɪ⁵⁵tuɯ⁵⁵b⁴⁴|su⁵⁵|dʑɪ²¹|dɪ⁴⁴
||zi¹³|tɕe⁵³
dᴀ²¹bo³³|t‘o³³|dʐə²¹|ɣᴀ³³
ʔi⁵⁵lɑ⁵⁵|ni³³kɑ³³|c‘e⁵⁵le⁵⁵|zɑ²¹
(zᴀ¹³)mᴀ¹³|(ᴀ³³)sɪ⁵⁵|ke¹³|ɣɯ²¹
kε̠³³|lɪ³³|kε̠³³|sɪ⁵⁵
tʂ‘u²¹ɑ³³||lɑ²¹|zu²¹
p‘ɑ⁵⁵|li⁵⁵|p‘ɑ⁵⁵|sɪ³³
mv̠³³||dzʌ²¹do²¹|
dʐ‘ε³³|zɪ̠⁵⁵||mu³³
dʐɑ³³|ȵi³³|dʐɣ³³|mu³³
da²¹bo⁵⁵|t‘o³³|dʐɣ³³|
ta²¹bo³³|t‘o³³|bo³³|ʑi²¹
bo³³|t‘o³³||ɣᴀ²¹
dᴀ²¹bo³³|t‘o³³|tɕe²¹|ɣᴀ³³
|||'''
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for page,s in [(829,a),(830,b)]:
  for i,line in enumerate(s.splitlines(),1):w.writerow([page,f'{i:02}',*line.split('|'),*([''] if page==829 else [])])
