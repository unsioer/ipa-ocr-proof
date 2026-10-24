# -*- coding: utf-8 -*-
from pathlib import Path
import csv
strings={593:'''dzε̠³³ŋɔ²¹|ʑɔ²¹mu³³ʑɔ²¹gᴀ̠⁵⁵|tɔ⁵⁵di²¹ 或 dzə³³tɕe⁵⁵xo²¹
ŋɔ²¹|tɕe⁵⁵xo²¹|
ᴀ²¹dzε³³ŋɒ²¹||du̠²¹di³³
ŋo²¹ɑ³³|dʑu²¹vi³³|vi³³lɑ²¹ɑ²¹
ŋo²¹||
t‘o⁵⁵ŋo⁵⁵||
nu³³|fi̠³³ʂuu⁵⁵|fi̠³³ʂuu⁵⁵
nε³³ŋo²¹|qi²¹xɒ²¹|nε̠²¹k‘ε̠²¹
ŋo̠²¹³xu̠²¹³|vɪ⁴⁴t‘uu²¹|vɪ⁴⁴t‘uu²¹
t‘u²¹ŋu²²|ŋuu⁵⁵k‘ε²²|ŋuu⁵⁵k‘ε²²
ŋʉ²²tɕ‘ε⁵⁵|dʑɪ²¹k‘ε²²|dʑɪ²¹k‘ε²²
nɣ̠³³ŋɒ̠³³|vɣ̠²¹xo³³|
p‘uu⁴⁴lɪ²¹|ɣuu³⁵tɕ‘i⁴⁴|ɣuu³⁵do²¹ɪ²¹
p‘ɑn¹³mɑŋ¹³|bi¹³zɔ³³|bi¹³
dzε̠r²¹dzεr²¹ŋᴀ²¹|və⁵⁵k‘ᴀ²¹|ve⁵⁵k‘ᴀ²¹
mu⁵⁵di²¹hi³³|tɕi²¹|tɕi²¹
mᴀ⁵³ɣo³³|by³³k‘ei³³|by⁵⁵k‘ei³³
ma³³lε̠²¹|bɪ²¹lε̠²¹|ni⁵⁵dʑi³³
dzʅ⁵⁵miɑ⁵⁵|dzʅ⁵⁵gɑ²¹|
dzʅ⁵⁵miɑ⁵⁵|buu⁵⁵k‘ε⁴⁴|k‘i̠³³
mω³³gʌ²¹||
ŋo³³|nɪ²¹di⁴⁴ʑi³³|go⁵⁵dzε³³
mo³³|dzε³³|dzε³³bo³³o¹³
dzɣ²¹ŋᴀ²¹|vɣ⁵⁵k‘ᴀ²¹|və⁵⁵k‘ɑ²¹
ŋᴀ²¹|vɣ⁵⁵k‘ᴀ²¹|li⁵⁵k‘ᴀ²¹
ŋᴀ³³t‘ᴀ²¹|ve⁵⁵k‘ᴀ²¹|du̠³³
ŋᴀ²¹|ve⁵⁵k‘ɒ²¹|li⁵⁵k‘ɒ²¹
mu⁵⁵||'''}
def append(n,s):
 p=Path('data/ocr/D570_573_visual_readings.tsv');new=not p.exists()
 with p.open('a',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t')
  if new:w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
  for i,l in enumerate(s.splitlines(),1):
   a=l.split('|');w.writerow([n,i]+a+['']*(4-len(a)))
if __name__=='__main__':
 for n,s in strings.items():append(n,s)
