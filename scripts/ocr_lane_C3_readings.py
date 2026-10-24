# -*- coding: utf-8 -*-
from pathlib import Path
import csv
R=Path(__file__).absolute().parents[1]
def save(batch,data):
 p=R/f'data/ocr/{batch}_visual_readings.tsv'
 old=list(csv.DictReader(p.open(encoding='utf-8'),delimiter='\t')) if p.exists() else []
 for page,txt in data.items():
  rows=txt.strip('\n').splitlines();assert len(rows)==28,(page,len(rows))
  for i,line in enumerate(rows,1):
   cols=line.split('|');old.append(dict(pdf_page=page,dialect_id=f'{i:02}',**{f'c{j}':v for j,v in enumerate(cols,1)}))
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['pdf_page','dialect_id','c1','c2','c3','c4'],delimiter='\t');w.writeheader();w.writerows(old)
if __name__=='__main__':
 save('C161_164', {184: '''tsq³³ mo²¹|p‘ᴀ̠⁵⁵ ʑe³³|ʂɿ³³|pɣ̠⁵⁵
|ʑe³³ p‘ᴀ̠⁵⁵|ʂɿ³³ nʑi⁵⁵|ʂɿ³³ fə̠²¹
|||çi³³
|ʑɪ³³|çi³³|çi³³
|ʑe³³|tçi⁵⁵ çi³³|çi³³ fə̠²¹
mu²¹ tse³³|ʑi³³|ʂi³³|pi¹³
|ʑi³³|ʂɿ²¹ mo⁵⁵ lo⁵¹|ʂɿ²¹ mo⁵⁵ fə³³
si̠³³ ke³³|ʑi³³|ʂi⁵⁵|ʂi⁵⁵ fε³³ mɑ³³
|ʑi³³|po⁵⁵|po⁵⁵
tsᴀ⁵⁵ mo⁴⁴||çi⁵⁵ ni³³|çi⁵⁵ fᴀ³³
tsε⁵⁵ mo²²|ʑɪ²² ʑo̠²¹ lo²¹|si̤⁵⁵ mu³³|ʂi⁵⁵ fε²²
tsᴀ̠⁵⁵ bi²¹|n̰i³⁴ kɣ̠²¹ p‘iᴀ³³|çe̠³³ ne̠⁵⁵|çe̠³³ vi̠³³
tçi⁵⁵ mʙ²¹|bi³³ ku̠⁵⁵ ᴀ³³|xɪ⁵⁵ mʙ³³|xɪ⁵⁵ mʙ³³
||ʑe²¹ ŋo⁴⁴|ʑe²¹ pi¹³
tʂer³³ ʂer³³|mer³³ k‘u³³|ʂɿ³³ bie nu⁵⁵|ʂɿ³³ bie²¹ fε̠²¹
tse³³ be⁵⁵|mei³³ k‘u³³|ʂɿ²¹ buπ²¹|ʂɿ²¹（gu̠³³）
tsε²¹ bε³³||ʂɿ¹³|ʂɿ³³ xε³³
tsε⁵⁵ sε²¹|ɑ⁵⁵ k‘u²¹|çi⁵⁵ ŋu̠³³|çi⁵⁵ dʑu̠³³
|ʑie³³|ʂɿ²¹ ʔi̠⁵⁵|ʂɪ²¹ xuɑ³³
|ʑin³³|ʂɪ²¹ ʔy⁵⁵|ʂɿ²¹ be²¹ tʂε³³ xuɑ³³
|ʑʌ³³ tʂ‘ɣ⁵³|çi⁵⁵ nʑi⁵³|çi⁵⁵ xæ³³
sʐ²¹ tsɪ̠⁵⁵|ʑi³³|ʐɿ³³ ɣo⁵⁵|ʐɿ³³ gu³³
|ʑi³³|ʑi̠³³|ʐɿ³³ bo³³
|ʂu³³ ʑi̠³³ p‘e̠²¹|ʂɿ³³ nu⁵⁵|ʂɿ³³ fɑ̠²¹
|ʑe³³ p‘ie̠²¹|çi³³ nu⁵⁵|çi³³ bie²¹ fᴀ²¹
|ʑe³³ p‘e̠²¹|ʂɿ³³|ʂɿ³³ fε̠²¹
|mer³³ k‘ɣ³³ p‘ᴀ²¹|sɪ³³ ny⁵⁵|sɪ³³ fεr²¹
|ʑi³³|ʂɿ²¹|ʂɿ²¹''',185: '''ʂɪ²¹ p‘q̠²¹|ʔʌ⁵⁵ k‘ɔ³³ t‘u³³|ʔʌ⁵⁵ k‘ɔ³³ nᴀ̠²¹
ʂɪ²¹ p‘q̠²¹|ʔᴀ⁵⁵ k‘ᴀ³³ t‘u³³|ʔᴀ⁵⁵ k‘ᴀ³³ nᴀ̠²¹
|ᴀ⁵⁵ k‘ᴅ³³ t‘u³³|ᴀ⁵⁵ k‘ᴅ³³ nᴀ̠²¹
çi³³|ʔɑ⁵⁵ k‘u³³ tɭ‘u³³|ʔɑ⁵⁵ k‘u³³ nɑ²¹
lu²¹ çi⁵⁵|fie⁵⁵ k‘u³³ t‘u⁵⁵|fie⁵⁵ k‘u³³ nɑ³³
hi²¹ t‘u¹³ ʂi³³|fe³³ t‘u³³|fe²¹ nɑ³³
k‘o²¹ no̠²¹|ʔa³³ k‘a⁵⁵ ʂu̠³³|ʔa³³ k‘a⁵⁵ ne̠²¹
hε³³ ʂi⁵⁵|ᴀ⁵⁵ k‘ᴅ²¹ ɬu²¹ mɑ³³|ᴀ⁵⁵ k‘ᴅ²¹ ne³³ mo³³
po⁵⁵ bæ̠r²¹|ᴀ⁴⁴ k‘u³³ t‘u⁴⁴|ᴀ⁴⁴ k‘u³³
xε²² çi⁵⁵|ŋo²¹ ɬo²² ᴀ⁵⁵ k‘o²¹|ᴀ⁵⁵ k‘o²¹ k‘ᴀ²¹ dʑi̠²¹ mo³³
xε²² ʂi⁵⁵|ᴀ⁵⁵ k‘o²¹ lo²²|ᴀ⁵⁵ k‘o²¹ nʑɪ²²
biu³⁴ çi¹³|ᴀ³³ k‘ᴀ¹³|ᴀ³³ k‘ᴀ¹³ no̠⁵⁵
lᴅ⁴⁴ xɪ³³ mʙ³³|ʔᴅ⁵⁵ k‘ᴅ⁴⁴ p‘i²¹ ᴅ⁴⁴|ʔᴅ⁵⁵ k‘ᴅ⁴⁴ mʙ³³
ç̃e²¹ tçie¹³|loŋ¹³ k‘ɔ⁵³ p‘iu¹³|loŋ¹³ k‘ɔ⁵³ nɔ¹³
ʂɿ³³ bie²¹|xᴀ⁵⁵ k‘o³³ t‘u²¹|xᴀ⁵⁵ k‘o³³ n̰e³³
hi⁵⁵ ʂɿ²¹|ʔi⁵⁵ k‘ɑ²¹ fu̠⁵⁵|ʔi⁵⁵ k‘ɑ²¹ nɣ̠⁵³
ʂɿ¹³ k‘o³³|ʔɪ⁵⁵ k‘o³³ p‘u̠³³|ʔɪ⁵⁵ ko³³ nei⁵⁵
çi⁵⁵ do̠²¹|ʑi⁵⁵ k‘u²¹ p‘u³³|ʑi⁵⁵ k‘u²¹ ne̠³³
hi⁵⁵ ʂɿ²¹||ʔõ⁵⁵ k‘u²¹
mau¹³ ts‘au²¹||lu⁵⁵ k‘u²¹
ɣɑ⁴⁴ dzy⁴⁴ ʑi⁵⁵||
ʂɿ³³ t‘u³³ ʐɿ³³|hi⁴⁴ k‘ɣ³³ t‘u³³|hi⁴⁴ k‘ɣ³³ ne³³
|hi³⁵ k‘ɣ³³ a³³ tç‘u³³|hi³⁵ k‘ɣ³³ a³⁵ nɔ³⁴
|lo²¹ ʂɿ³³|ᴀ³³ k‘u³³ p‘ε²¹
|ᴀ⁵⁵ k‘o³³ t‘u²¹|ᴀ⁵⁵ k‘o³³ nie²¹
|xᴀ⁵⁵ k‘o³³ t‘u²¹|xᴀ⁵⁵ k‘o³³ nie³³
|xᴀ⁵⁵ k‘o³³ t‘u²¹|xᴀ⁵⁵ k‘o³³ nᴀ³³
|ʔi⁵⁵ k‘ɑ²¹ fu⁵⁵|ʔi⁵⁵ k‘ɑ²¹ nʑi̠³³'''})

