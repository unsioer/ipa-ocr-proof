# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''ŋə²¹ pɔ²¹ gᴀ⁵⁵|tɕ‘u²¹ ɕe²¹ pu³³|lɤ⁵⁵ t‘ɤ³³|vᴀ⁵⁵bu²¹mi³³tɕ‘i³³
ŋə²¹ gᴀ⁵⁵|tɕ‘u²¹ ɕe²¹ pu³³|lɤ⁵⁵ t‘ɤ³³|p‘ǫ²¹
nɒ²¹ ku³³ du⁵⁵|ts‘ɒ²¹ xe̠²¹ pu³³||lᴀ⁵⁵ be²¹
|tɕ‘o²¹ k‘ɒ³³|tɕ‘o³³ ṇ²¹|bu²¹
ko³³ k‘ə⁵⁵|tʂ‘ɔ²¹ k‘ɯ³³||lɑ¹³ p‘ə²¹ k‘ə²¹
ŋu̠³³ nu¹³|tɕ‘y²¹ t‘o²¹|tɕ‘y²¹ t‘o²¹ tsɪ¹³|la³³ tɑ⁵⁵
tʂ‘ʅ⁵⁵ mə⁵⁵ k‘u̠²¹||lɒ̠⁵⁵ʐɑ⁵⁵lɯ³³puɯ³³|le̠²¹pe̠²¹dzʅ³³
lɛ³³ɣɯ²¹nɒ³³qo⁵⁵|lɛ³³ ɣɯ²¹|lɛ³³ tsi̠⁵⁵|pu²¹ tɕ‘ɛ²¹
|tɕio³³ bo³³ duɯ³³|tɕ‘io³³ tsei⁵⁵|vᴀ⁵⁵ p‘o̠²¹³
ko⁵⁵ lɛ²² ɣɯ²¹|tʂ‘o²¹ lɛ³³ po⁵⁵|tʂ‘o²¹ po⁵⁵ tsi̠⁵⁵|ve̠²¹ p‘ᴀ²²
lɛ²²gu²¹ᴀ⁵⁵do²²p‘ɪ⁵⁵|k‘o²¹ po⁵⁵|k‘o²¹ po⁵⁵ tsi⁵⁵|pɛ²² lɪ̠²¹
kᴀ⁵⁵lᴀ⁵⁵ nɛ³³|lᴀ³³ kᴀ³³|lᴀ³³ ts‘e̠³³|kɒ³³ bu̠²¹
ku⁵⁵tɕi̠⁵⁵mɒ³³|ts‘u⁴⁴ pu⁵⁵|ts‘u⁴⁴ pu⁵⁵|nɒ³³ bɑ³³mɒ³³
dɔ⁴⁴ koŋ⁴⁴|koŋ⁴⁴ loŋ⁵³|koŋ⁴⁴ loŋ³³|kua⁴⁴
ko³³ ler²¹tsɪ̠²¹|tʂ‘o³³ po³³|tʂ‘o³³ po³³ tsɪ̠²¹|ler²¹ p‘u³³
ɪ̣⁵⁵ wu²¹|sɛ²¹ ṇ²¹ ku²¹|le²¹ ʑi⁵⁵ t‘y³³|lɪ²¹ pɑŋ²¹ tsɪ³³
zɪ¹³tsɪ⁵⁵ɛ²¹sei²¹|lu̠¹³ ṃ²¹bei²¹ k‘u̠¹³|lo³³ t‘y³³|p‘ᴀ¹³k‘ɛ¹³dzɪ²¹
li³³ vuɯ²¹|ɑ̠³³ kə̠³³ lə̠³³|ɑ̠³³ kə̠³³ lə̠³³|bɯ³³
li⁵⁵ tsɪ̠²¹ kɑ⁵⁵ti̠²¹|tʂ‘u̠²¹ bi⁵⁵|tʂ‘u̠²¹ t‘y²¹|kɑ⁵⁵ me⁵⁵
li⁵⁵ tsɪ̠²¹kɑ²¹ka⁵⁵ta²¹|tʂ‘u²¹ be⁵⁵|suɑŋ⁵⁵su⁵⁵t‘ɛ³⁴|ʔa²¹ p‘ɑ⁵⁵dzuɯ³³
lɛ³³tsɪ⁵³kv̩³³kɑ³³dɤ²¹tʂ‘ʅ³³|kɑ⁵⁵ kæ⁵³|li³³ bɤ²¹|le³³ pæ³³
liɛ³³ da³³ ŋa³³|li²¹ t‘i²¹|li²¹ t‘i²¹ tsɪ⁵⁵|liɛ⁴⁴ bɒ³³
ku³³ tsi⁵⁵|fu²¹ li̠²¹|fu²¹li²¹bi²¹tsɪ⁵⁵|lɛ¹³ ba³³
ko³³lɛ²¹|ts‘o³³po³³|ts‘o³³tsi̠²¹|pɛ²¹le̠²¹
ko³³lɛ²¹|ts‘o³³po³³|ts‘o³³po³³tɕi̠²¹|lie̠²¹p‘ɤ³³
xo⁵⁵bo²¹pɛ⁵⁵|ts‘o³³po³³|lɛ²¹tɕ‘e³³|p‘u³³lie̠²¹
ko⁵⁵ler²¹tɕi̠²¹|ts‘o³³po³³|ts‘o³³po³³tɕi̠²¹|lᴀ²¹tᴀ³³
||ɕᴇ²¹ṇ²¹ku²¹|li̠²¹p‘ɑŋ²¹tsɪ³³'''
with Path('data/ocr/C181_184_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for i,l in enumerate(s.splitlines(),1):w.writerow([204,i]+l.split('|'))
