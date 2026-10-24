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
 save('C185_188',{208:'''lᴀ̠⁵⁵ tʂɿ³³|lᴀ̠⁵⁵ mo̠²¹|lᴀ̠⁵⁵ tʂɿ³³ tço⁵⁵|lᴀ̠⁵⁵ tʂɿ³³ kɔ³³
lᴀ̠⁵⁵ tʂɿ³³|lᴀ̠⁵⁵ mo̠²¹|lᴀ̠⁵⁵ tʂɿ³³ tço⁵⁵|lᴀ̠⁵⁵ tʂɿ³³ kᴀ³³
lᴀ̠⁵⁵ tçɣ³³|lᴀ̠⁵⁵ mo̠²¹||
lɑ̠²¹ tʂɿ³⁵|lɑ̠²¹ mu³³|lɑ̠²¹ tʂɪ³³|ko³³ k‘ε³³
la̠¹³ tʂɯ⁵⁵|la̠¹³ mu²¹||
lɑ³³ tʂu³³|lɑ³³ tʂu³³ mo⁵⁵|lɑ³³ tʂu³³ tçu⁵⁵|lɑ³³ tʂu³⁵ dz̠i¹³
le⁵⁵ ṇ³³|le⁵⁵ ṇ³³ mb³³|le⁵⁵ ṇ³³ pa⁵⁵|le⁵⁵ ṇ³³ ku̠³³
le̠²¹ tʂi³³|le̠²¹ tʂi³³ mɑ³³|le̠²¹ tʂi³³ ni²¹ mɑ³³|le̠²¹ tʂi³³ kɔ⁵⁵ go²¹
lᴀ⁵⁵ tʂɿ³³|lᴀ⁵⁵ m̪³³ tʂɿ³³||lᴀ³³ tʂɿ³³ ko⁴⁴
le̠²¹tʂi³³mo³³|le̠²¹tʂi³³mo³³bi²¹ tᴀ²¹mo³³|le̠²¹tʂi³³mo³³ni²¹luɯ⁵⁵ t‘ɯ⁵⁵|le̠²¹ tʂi³³ mo³³z³³ ku³³ t‘ɯ⁵⁵
lɪ̠²¹ tʂu³³|lɪ̠²¹ mo²²|lɪ̠²¹ tʂu³³ni²¹nuɯ⁵⁵tç‘ε²²|lɪ̠²¹tʂu³³tʂʌ³³ku³³tç‘ε²²
lo⁵⁵ mo̠²¹|lo⁵⁵ mo̠²¹ ʑi¹³|lo⁵⁵ me²¹ hε⁵⁵|lo⁵⁵ mo̠²¹ su³³
la⁴⁴ tʂu²¹ mb³³|la⁴⁴ mᴅ³³ ki⁵⁵|dzu³⁵ mu⁴⁴|ts‘ɯ²¹ muɯ³⁵
lo⁴⁴ ɔ⁴⁴|lɔ⁴⁴ mɔ²¹|lɔ⁴⁴ɔ⁴⁴|lɔ⁴⁴ ɔ⁴⁴ koŋ¹³
lie̠²¹tʂɿ⁵⁵|lie̠²¹mo̠²¹ tʂɿ⁵⁵|dzo̠²¹ʔɪ⁵⁵ do²¹|lie²¹kᴀ⁵⁵tʂɿ⁵⁵
lɪ̠³³ ṇ⁵⁵zɑ²¹|lɪ̠³³ ṇ⁵⁵ mɑ³³ ko³³|lɪ̠³³ ṇ⁵⁵k‘u̠²¹sɪ⁵⁵pa²¹|lɪ̠³³ ṇ⁵⁵ku⁵⁵lu⁵⁵mɑ³³
lei⁵⁵ ʔɪ³³|lei⁵⁵ʔɪ³³mo³³||
le̠²¹ ni³³|le̠²¹ mo³³|lo̠²¹ ni³³ɑ⁵⁵moi³³|le̠²¹ni³³ka⁵⁵t‘e²¹
lᴀ̠²¹ ʔi̠⁵⁵|lᴀ̠²¹p‘ɑ²¹ mu³³||lᴀ̠²¹ʔi̠⁵⁵kɑ⁵⁵lɑ⁵⁵
la²¹ ʔy⁵⁵|la²¹ ʔy⁵⁵ ɣnɑ²¹|la²¹ʔy²¹ti⁵⁵ ə⁵⁵ ko⁵⁵|la²¹ʔy⁵⁵ka⁵⁵la⁵⁵ka⁵⁵
le⁵⁵ ṇi³³|le³³ ṇi³³ mɷ³³|le³³ṇi³³ṃ³⁵t‘æ³³|le³³ṇi³³li³³li³³t‘æ³³
li⁵⁵ tʂɿ³³|li⁵⁵ mo⁵⁵|zɪ⁵⁵ lᴅ³³ d‘i³³|mᴅ²¹ ṇa³³ zo⁵⁵
lo⁵⁵ tçɪ³³|lo⁵⁵ mo²¹||
le̠²¹tʂɿ⁵⁵|le̠²¹mo²¹|dzo⁵⁵ɣe⁵⁵tʂɿ⁵⁵|le̠²¹tʂɿ⁵⁵
lie̠²¹tʂɿ⁵⁵|lie̠²¹mo²¹tʂɿ⁵⁵|dzo²¹ŋe⁵⁵tsɪ⁵⁵|ᴀ⁵⁵kᴀ⁵⁵tsɪ⁵⁵
lie̠²¹tʂɿ⁵⁵|lie̠²¹mu²¹|dzo²¹ne⁵⁵tʂɿ⁵⁵|kᴀ⁵⁵tʂɿ⁵⁵mo²¹
lᴀ̠²¹tsɪ⁵⁵|lᴀ̠²¹mo²¹|ᴀ⁵⁵me̠²¹le⁵⁵to⁵⁵bᴀ⁵⁵|ᴀ⁵⁵kᴀ⁵⁵tsɪ⁵⁵
li̠²¹ṇ⁵⁵|li̠²¹ṇ⁵⁵ma³³ko³³||'''})
