# -*- coding:utf-8 -*-
from pathlib import Path
import csv
p=Path('data/ocr/D618_621_visual_readings.tsv')
a='''bi²¹；tʂɔ³³|vɔ³³|tʂɔ³³；bi²¹
tʂᴀ³³|tʂᴀ³³|tʂᴀ³³
tʂɔ³³|tʂɔ³³|tʂɔ³³
tʂo³³|tʂo³³|tʂo³³
tʂo⁵⁵|tʂo⁵⁵|tʂo⁵⁵
gu²¹lu²¹tʂo¹³|ve³³|tʂo¹³
və³³lə³³tʂu̠³³|tʂu̠³³tʂu̠³³|tʂu̠³³tʂu̠³³
tʂo³³|vɛ⁵⁵|tʂo³³
tʂo⁴⁴|tʂo⁴⁴|tʂo⁴⁴
ᴀ³³vɛ²²tʂu̠³³|tʂu̠³³|ᴀ³³vɛ²²tʂu̠³³
tçɯ³³|tçɯ³³|tçɯ³³
tᴀ⁵⁵bi̠³³|tᴀ⁵⁵bi̠³³|tsɔ⁵⁵
tsu³³|tsu³³|tsu³³
vie¹³|vie¹³|vie¹³
tʂᴀ⁵⁵|ver⁵⁵ler²¹tʂᴀ⁵⁵|tʂᴀ⁵⁵
tʂu⁵⁵|vɑ³³|tʂu⁵⁵
ᴀ³³vᴀ³³lᴀ³³|vᴀ³³|kun³³
tʂɑ̠³³|vɑ⁵⁵|tʂɑ̠⁵⁵
tçi⁵⁵li⁵⁵tʂɑ⁵⁵|tçi⁵⁵li⁵⁵tʂɑ⁵⁵|tʂɑ⁵⁵
tʂɑ⁵⁵|tʂɑ⁵⁵|tʂɑ⁵⁵
zɤ⁵³|mv̠³³le³³lʌ²¹|zɤ³³
tço³³|gu²¹lu²¹tço³³|tço³³
tço³³|tço³³|tço³³
vɛ²¹lɛ²¹tçᴀ⁵⁵|vɛ²¹lɛ²¹tçᴀ⁵⁵|bɤ⁵⁵lɤ²¹lu³³
vɛ⁵⁵lɛ²¹tsᴀ⁵⁵|vᴀ³³|tsᴀ⁵⁵
vɛ⁵⁵lɛ²¹tʂᴀ⁵⁵|vɛ⁵⁵lɛ²¹tʂᴀ⁵⁵|tʂᴀ⁵⁵
ver⁵⁵lɛr²¹tsᴀ⁵⁵|vɛr⁵⁵lɛr²¹tsᴀ⁵⁵|tʂᴀ⁵⁵
tʂṳ⁵⁵|tʂṳ⁵⁵|tʂṳ⁵⁵'''
b='''ɬə²¹|ɬə²¹|ʔo³³mo̠³³tʂɔ³³|k‘ᴀ̠⁵⁵
ɬə²¹ 或 tʂɤ³³|ɬə²¹|ku³³ti³³tʂɔ³³|k‘ᴀ⁵⁵
ŋe²¹|ŋe²¹|p‘u̠²¹|k‘ᴀ̠⁵⁵
ŋɤ²¹|ŋɤ²¹|ʔu²¹mɛ³³tu³³pu³³|k‘ɑ̠²¹
mb‘i²¹|ɬə̠²¹|pə³³|k‘ɑ̠¹³
|ɬɤ³³ 或 lɤ³³|pie³³|k‘ɑ¹³
tʂu̠³³tʂu̠³³|ʔə³³tʂu̠³³|po⁵¹|
tç‘ɪ²¹|ŋɤ̠²¹|pɔ³³|t‘ɔ³³
nei³³|ŋə̠²¹|ʂᴀ⁵⁵tu³³|k‘ᴀ⁵⁵
t‘o²²ɛ³³lu̠³³bu²¹pi̠³³|ŋu³³tʂɛ²²|ə⁵⁵mᴀ⁵⁵pu³³|t‘o²²tʂɛ²²
ŋu²²lu̠²²|ɬɛ²²lu̠²²|to³³pu̠³³|tç‘ɪ²¹
ndʑe¹³|ŋɔ⁵⁵|tɔ¹³|kᴀ³³
ŋu̠³³|ŋu³³|po³³çi³³|t‘i̠²¹
mɛ¹³|ça⁴⁴ŋge²¹|pu⁵³|ça¹³
ko⁵⁵lu̠³³|ɬu̠³³lu̠³³||t‘ie̠²¹ 或 ko⁵⁵
ʔnu³³|ŋɑ³³|tɑu⁵⁵|ʔmɑ⁵⁵
zʅ³³tṳ³³lo³³|zʅ³³tṳ³³lo³³|p‘u⁵⁵xo²¹|tɑu³³
nɑ³³gɑ³³|lə³³ 或 na³³go³³|vu⁵⁵mɛ⁵⁵po³³|tu⁵⁵ŋɑ³³
ʔɪ³³|ŋɑ²¹||tʂṳ³³
mi̠³³|ŋɑ³³|ta²¹to⁵⁵|ʔõ⁵⁵
gɤ⁵⁵|lɤ⁵⁵ʂʅ⁵³|dʑʅ³³dʑi²¹ts‘ɔ³³|kɑ³³
lɪ̠³³tsɪ̠³³|lɪ̠³³ts‘ɪ̠³³|tçɔ³³pa³³|k‘ui⁵⁵
lɪ̠³³ts‘ɪ̠³³|tço³³|tçu̠³³pa³³|tso²¹
ko⁵⁵lu³³|ɬu³³lu³³|pu³³|tç‘e²¹
ko⁵⁵lu̠³³|ɬu̠³³lu̠³³|po⁵⁵ts‘o⁵⁵|tç‘e̠²¹
ko⁵⁵lu̠³³|lu̠³³|pu̠³³|t‘i³³
ko⁵⁵lɤ̠³³|ɬɤ³³lɤ³³|dɔ⁵⁵dɔ⁵⁵tᴀ³³|tᴀ̠²¹
|ŋɑ³³|tin³³tɑu⁵⁵|tɑu²¹'''
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,s in [(641,a),(642,b)]:
  for i,l in enumerate(s.splitlines(),1):w.writerow([n,f'{i:02}',*l.split('|'),*([''] if n==641 else [])])
c='''t‘ɤ⁵⁵ 或 ŋg‘u²¹；mb‘i²¹|ndʑʅ³³|ȵi̠⁵⁵
t‘ɤ⁵⁵|t‘ɤ⁵⁵|ȵi̠⁵⁵
tsᴀ̃⁵⁵|tsᴀ̃⁵⁵|ɣu̠⁵⁵⁵
ti³³|ti³³|lɛ²¹
mb‘i³³||dʑu³³
dʑi³³p‘i³³t‘ɑ¹³|t‘ɑ¹³|（tʂ‘u³³lo³³）zɪ³³
p‘ɯ⁵¹|p‘ɯ⁵¹|ne²¹
tsɔ⁵⁵|tsɔ⁵⁵|lɛ̠²¹
tsᴀ̠̃²¹³|tsᴀ̠̃²¹³|zei³³
pᴀ⁵⁵|tsᴀ̠³³|lɛ³³ 或 zi̠³³
tsᴀ̃³³|tʂuᴀ̃²¹|lɛ²²
tɔ¹³|tɔ¹³|dʑᴀ³³
bɪ³⁵|bɪ³⁵|xu³³
tui⁴⁴|tui⁴⁴|na⁵³
tʂo̠³³|tʂo̠³³|ȵi̠²¹
t‘u³³di²¹hi³³|t‘u³³di²¹hi³³|gɤ̠³³
p‘oŋ⁵⁵|zɪ⁵⁵|zɪ⁵⁵
t‘ɑ³³|t‘ɑ³³|ni̠⁵⁵
dṳ²¹|dṳ²¹|ʔɪ̠⁵⁵
p‘oŋ⁵⁵|p‘oŋ⁵⁵|ȵan²¹
t‘ɤ⁵⁵|t‘ɤ⁵⁵ɣɑ³³|t‘ɤ⁵⁵ɣɑ³³
dʑ‘ɛ³³|dʑʅ³³|ȵɛ³³
go³³|bɛ³³|vu̠⁵⁵
bɛ³³||lu²¹tso²¹
t‘ie²¹ 或 tɤ²¹||lu³³
tʂo³³||li²¹
tso³³||nie²¹
t‘u³³||t‘u³³'''
d='''ts‘e²¹；do̠²¹；bo̠²¹|dze²¹ 或 do̠²¹|bo̠²¹|ts‘i̠²¹
ts‘e²¹|du̠²¹|ɬɤ̠²¹|ts‘i̠²¹
ɬɛ̠²¹|ɬɛ̠²¹|ɬɛ̠²¹|ts‘i²¹
bɛ²¹|bɛ²¹|bɛ²¹|ts‘ɪ³³
bə²¹|bə²¹|bə²¹|ts‘i³³
be¹³（tçy²¹lie³³）|be¹³|（dʑe²¹）ɬe⁵⁵|gɪ³³
do²¹|kɔ³³tç‘i³³|kɔ³³tç‘i³³|t‘ɯ³³
t‘ɛ³³ts‘ɪ²¹|t‘ɛ³³ts‘ɪ²¹|pɛ̠²¹|ts‘i³³
bær²¹³|du̠²¹|bær²¹³|tsei³³
t‘ᴀ³³tsi²²|pᴀ³³ 或 lo̠³³|pᴀ²²|tsi̠³³
bɛ²²|bɛ²²|bɛ²²|tsi³³
biᴀ¹³ts‘ɛ²¹|biᴀ¹³|biᴀ¹³|dɤ¹³
tç‘i²¹|ɣω²¹|bi²¹|dʑi³⁵k‘i²¹
ti⁴⁴|ti⁴⁴|ti⁴⁴|to²¹
tç‘e²¹ 或 ber²¹|do²¹|ber²¹|tsɪ̠³³ts‘ɪ³³
tçi⁵⁵|be⁵⁵|be⁵⁵|tç‘ɪ³³
tsei³³|tsei³³|ts‘ei³³|ts‘ei⁵⁵
pə³³|pə³³|lə³³|tsi³³
nɑ⁵⁵|nɑ⁵⁵|ts‘i⁵⁵|ts‘ie³³
ts‘e⁵⁵|ts‘e⁵⁵|ts‘e⁵⁵|dza³³
ts‘o³³tç‘i³³|ts‘ɔ³³tç‘i³³|ts‘ɔ³³tç‘i³³|t‘ɤ⁵⁵sɪ⁵³
ts‘i³³|ts‘i³³|ɬie³³|tçɔ³³gue³³
ts‘i³³|ts‘i³³|ɬɛ³³|gɛ³³
ts‘e²¹|ts‘e²¹|tç‘e²¹|tç‘i³³
bɛ²¹|bɛ²¹|çe²¹gᴀ²¹|tç‘i³³
bɛ²¹|bɛ²¹|çie̠²¹gᴀ²¹|tç‘i³³
bɛr²¹|bɛr²¹|sᴀ̠²¹gɔ²¹|tç‘i³³
ʑa¹³|fu̠³³|bᴇ⁵⁵|tç‘i³³'''
with p.open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for n,s in [(643,c),(644,d)]:
  for i,l in enumerate(s.splitlines(),1):w.writerow([n,f'{i:02}',*l.split('|'),*([''] if n==643 else [])])
