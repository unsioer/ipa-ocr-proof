# -*- coding: utf-8 -*-
import csv
from pathlib import Path
p=288
s='''kɔ³³ zɿ³³|ɦə²¹nd‘u⁵⁵|ᴀ²¹ŋg‘o̠³³|ŋg‘o̠²¹ti³³
kə³³ zə³³|zə²¹ do⁵⁵|ʔᴀ²¹go̠³³|ku²¹ ti³³
zə²¹|ɦə²¹ ndu⁵⁵|ɦə²¹ŋg‘o̠²¹|ŋg‘o̠²¹ te²¹
zɛ²¹ mu²¹|ɦɛ²¹ nd‘o⁵⁵|ɦɛ³³ ŋg‘u⁵⁵|ŋg‘u²¹ ti²¹
ɦə²¹ dzə²¹|ɦə²¹ nd‘ɔ⁵⁵|ɦə²¹ ŋg‘u⁵⁵|ŋg‘u²¹ ti²¹
ze²¹ mo²¹|hi²¹ du³³|ŋgo²¹ k‘ɤ³³|ŋgo²¹ t‘ɤ²¹
dʑi³³ be⁵¹ mɒ³³|ku̠³³ tʂɿ³³|ʔə⁵¹ k‘i̠²¹|ʔə⁵¹ k‘i̠²¹lɒ³³du̠³³
zi²¹ mɑ³³|hɛ³³ du²¹|ᴀ³³ qɒ²¹|ᴀ³³qɒ²¹ts‘i²¹
zæ̠r²¹³|hɛ̠̃²¹³ du̠²¹|hɛ̠̃²¹³ gu̠²¹|hɛ̠̃²¹³ gu̠²¹buɯ⁵⁵
zɛ²² po²²|xɛ²² do²¹|xɛ²²go³³ 或 ᴀ³³go³³|go³³ t‘i²²
zɛ²² mo²²|xɛ²² do²¹|xɛ²² go²²|xɛ²² go²² tsi³³
zᴀ̠³³|n̥ᴀ̠³³ne̠³³|gɤ̠²¹ dɤ¹³|go̠²¹ t‘ɛ̠²¹
ʑi²¹ mɒ³³|ʑɿ³³ dɯ³⁵|gɒ³³ pɿ⁵⁵|gɒ³³ lɒ³³ bɯ²¹
pa⁴⁴ mɔ²¹|ʑe²¹ ʂoŋ¹³|tʂu²² kɔ²¹|tʂu⁴⁴ kɔ²¹kɑŋ⁵³
ʐer²¹|də²¹ lə³³|lo²¹go²¹|go²¹ tᴀ³³
zɿ⁵⁵ dzɿ⁵⁵|hi⁵⁵ du̠²¹|ɑ⁵⁵ c‘ɑ²¹|ɑ⁵⁵ c‘ɑ²¹ti⁵⁵loŋ²¹
|hei¹³ du̠²¹|ᴀ³³ k‘ɛ²¹|
ʑi³³ bɑ³³ mɒ³³|xɿ³³ du̠²¹|ɑ⁵⁵ du²¹|ɑ⁵⁵ du²¹ ti̠³³
||ɑ⁵⁵ tɕ‘i²¹|kᴀ³³ tɕ‘i²¹tʂ‘u̠⁵⁵
ti⁵⁵ dzɿ⁵⁵|tʂ‘uɑŋ¹³ tsɿ³³|k‘a³³ k‘ɯ²¹|meŋ¹³ k‘ɑŋ²¹
zɿ²¹ dʑɿ²¹|kv̠⁵⁵ zɑ⁵³|ka⁵⁵ mv̠⁵⁵|
zi⁴⁴ zɤ³³|ʂɿ³³ li⁵⁵|g‘ui²¹li³³|g‘ui²¹ t‘u²¹
ʑi⁵⁵ zɿ³³ bo³³|ʑi³³ n̥i⁵⁵ zi³³|ɿ²¹ k‘o³³|ɿ²¹ k‘o³³ mo²¹t‘u²¹
t‘o³³zɛ³³|xe²¹do²¹|go²¹|go²¹ti⁵⁵
zɛ²¹mo²¹|xie²¹do²¹|xie²¹go²¹|go²¹ti⁵⁵
zɛ²¹mo²¹|xie²¹do²¹|go²¹mo²¹|go²¹ti⁵⁵
zer²¹tɤ²¹|ts‘uᴀ²¹tsɿ²¹|lo²¹go²¹|go²¹ti⁵⁵
zɿ⁵⁵ku̠⁵⁵|hi⁵⁵du̠²¹|ɑ⁵⁵tɕ‘ɛ²¹|ɑ⁵⁵tɕ‘ɛ²¹du̠²¹'''
f=Path('data/ocr/C265_268_visual_readings.tsv')
with f.open('w',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|')])
p=289
s='''ŋg‘o̠²¹ tɔ³³|ŋg‘o̠²¹ bu̠ɯ⁵⁵|ŋg‘o̠²¹ p‘i⁵⁵
lᴀ̠⁵⁵ ʂᴀ̠⁵⁵|go̠²¹ dʑi̠²¹|ʔᴀ²¹ go̠³³p‘i⁵⁵
||ɦ‘ə²¹ŋg‘o³³p‘e⁵⁵
|ŋg‘u²¹bu̠ɯ²¹|ŋg‘u²¹p‘i⁵⁵
||ɦə²¹ŋg‘u³³pi⁵⁵
ŋgo²¹k‘ɤ³³tie̠³³du³³|ŋgo²¹k‘ɤ³³tʂo¹³die³³|ŋgo²¹k‘ɤ³³p‘u⁵⁵
ʔə⁵³k‘i²¹to⁵³du̠³³|ʔə⁵³k‘i²¹nio⁵³|ʔə⁵³k‘i²¹t‘i²¹
ᴀ³³qɒ²¹tɬo⁵⁵du²¹|ᴀ³³qɒ²¹q‘uɑ²¹|ᴀ³³qɒ²¹p‘i²¹
hɛ̠̃²¹³gu̠²¹ɕiᴀo³³|hɛ̠̃²¹³gu̠²¹nᴀ³³tʂo⁴⁴|hɛ̠̃²¹³gu̠²¹p‘i²¹
xɛ²²go³³tu̠³³to²²|xɛ²²go³³tʂu³³mᴀ³³|xɛ²²go³³p‘i²¹
xɛ²²go²²ɕo²²|xɛ²²go²²tɕɯ³³|xɛ²²go²²p‘i²¹
go̠²¹ lɒ⁵⁵|go̠²¹tsɒ⁵⁵|gɤ̠²¹di¹³tɛ̠²¹
gɒ³³lɒ³³ts‘o²¹|gɒ³³tsɯ³³t‘ɯ²¹|gɒ³³ p‘ɯ⁴⁴
tʂu⁴⁴ kɔ²¹lɑŋ⁵³|i̠²²kɑŋ⁴⁴tʂu²¹|tʂu⁴⁴kɔ²¹kɑŋ⁵³p‘i⁵³
lo²¹go²¹tᴀ³³|lo²¹go²¹tʂᴀ⁵⁵|lo²¹go²¹p‘ie²¹
|ɑ⁵⁵ c‘ɑ²¹bɤ̠³³tsɿ⁵⁵|
||ᴀ³³k‘ɛ³³ p‘ei⁵⁵
ɑ⁵⁵du²¹kɑ⁵⁵du³³|ɑ⁵⁵du²¹ɛ̠³³li³³zo²¹|ɑ⁵⁵du²¹p‘i²¹
ɑ⁵⁵tɕ‘i²¹kᴀ³³du̠⁵⁵||ɑ⁵⁵tɕi²¹ p‘i²¹
k‘a³³k‘ɯ²¹çau³³tsɿ³³||k‘a³³k‘ɯ²¹puɯ³³
kɑ⁵⁵mv̠³³dzo⁵⁵lo³³|kɑ⁵⁵mv̠³³pæ³³dɤ³³|kɑ⁵⁵mv̠⁵⁵pæ³³
g‘ui²¹li³³pi⁵⁵du³³||gui²¹li³³p‘i²¹
lɑ³³ li³³|sɿ³³ tɕo³³ lo³³|ɿ²¹ko³³sɿ̠³³p‘i²¹
go²¹tᴀ³³|go²¹tɕᴀ⁵⁵pu̠²¹|go²¹mo²¹p‘ɤ²¹
go²¹tᴀ³³|go²¹tsᴀ⁵⁵|xie²¹go²¹p‘ɤ²¹
go²¹tᴀ³³|go²¹tsᴀ⁵⁵mo²¹|go²¹p‘e²¹
lo²¹go²¹tᴀ³³|go²¹tsᴀ⁵⁵|lo²¹go²¹p‘ie²¹
ɑ⁵⁵tɕ‘ᴇ²¹tin²¹nᴇ⁵⁵tu̠⁵⁵|ʑɑ²¹tsɿ³³|'''
with f.open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|'),''])
p=290
s='''ndʑ‘o̠²¹tʂᴀ̠²¹；ndʑ‘o̠²¹bɑ̠²¹|ɦə²¹go²¹mo²¹|n̥e⁵⁵ tʂɿ³³|n̥e⁵⁵ tʂɿ³³xu̠²¹kɤ̠²¹
lᴀ̠²¹ɣᴀ̃³³tsɿ²¹|ʔᴀ²¹go̠³³mo̠²¹|lu²¹ bu³³|lu²¹ bu³³xu̠²¹kɤ̠²¹
||ŋe̠⁵⁵ lo³³|ŋe̠⁵⁵ lo³³ke̠²¹
ʔɑ³³nɑ̠³³ni̠²¹||ni̠²¹ lu²¹|
hə²¹ŋg‘u³³ŋi⁵⁵duɯ²¹|ɦə²¹ŋg‘u³³mu²¹|ŋie¹³də²¹|ŋie¹³də²¹xuɯ³³duɯ⁵⁵
lɒ³³ɣuɑ²¹tsui³³|ŋgo²¹k‘ɤ³³mo²¹||
dʑo̠⁵³ k‘ə⁵³|ʔə⁵³k‘i̠²¹mɒ³³|ni̠²¹ tɕi̠³³|ni̠²¹tɕi̠³³t‘o⁵⁵
ᴀ³³qɒ²¹q‘i⁵⁵|ᴀ³³qɒ²¹mɑ³³|ni⁵⁵ lɒ²¹|ni⁵⁵lɒ²¹sɒ²¹guɯ³³
hɛ̠̃²¹³gɑ̠²¹dʑu̠³³duɯ⁴⁴|tᴀ̠²¹³mə̠̃²¹|n̥ɿ⁵⁵ lu³³|n̥ɿ⁵⁵lu³³kə³³
dʑu̠³³le̠²¹vᴀ̠³³|tᴀ̠⁵⁵mu̠²¹|ni⁵⁵ lo²²|ni⁵⁵lo²²xuɯ²²to²²
mu̠ɯ²¹k‘ɯ⁵⁵|xɛ²²go²²ɣɛ²¹mo²²|n̥ɿ⁵⁵ lo²¹|n̥ɑ⁵⁵o²¹xuɯ²²ku̠ɯ³³
xu⁵⁵tɕi̠⁵⁵|tᴀ¹³ me̠²¹|ni¹³ tse³³|ni¹³ tse³³kɤ⁵⁵
gɒ³³la⁴⁴kɿ⁵⁵|gɒ³³de²¹mɒ³³|ni⁵⁵puɯ³³luɯ³³|ni⁵⁵puɯ³³luɯ³³t‘o²¹du²¹
tʂu⁴⁴kɔ²¹k‘u¹³|tʂu⁴⁴kɔ²¹du¹³|tɕo⁵³ ze²¹|tɕo⁵³ ze²¹ mo²¹ʑɑŋ¹³
go²¹ bie̠³³|go²¹ti⁵⁵lo²¹go²¹|n̥e̠²¹ lo³³|n̥e̠²¹ lo³³dʑᴀ̠³³
|ɑ⁵⁵ c‘a²¹ta⁵⁵meŋ³³|tse⁵⁵ be³³|tse⁵⁵ be³³t‘o¹³ts‘ɿ³³
|ᴀ³³k‘ɛ³³mo⁵³||
ɑ⁵⁵du²¹k‘ɑ³³du³³|la̠³³ gu³³|ni⁵⁵ tɕɿ̠³³|ni⁵⁵tɕɿ̠³³gɛ³³t‘u²¹
||nie²¹ tʂu⁵⁵|nie²¹tʂu⁵⁵pi⁵⁵hyu³³
k‘a³³k‘ɯ²¹tʂu⁵⁵lu⁵⁵pu³³|k‘a³³k‘ɯ²¹ɣuɑ²¹|ts‘u²¹ p‘ɣ²¹|ts‘u²¹p‘ɣ²¹duɑ²¹sɿ⁵⁵
ka⁵⁵mv̠³³pe³³dɤ²¹|dɒ²¹kɑ⁵⁵mv̠³³|tsui⁵⁵|tsui⁵⁵ bɯ³³
ba²¹ la⁴⁴ tsɿ³³||tso³³ vi⁵⁵ pa³³|tso³³vi⁵⁵pa³³tsɿ⁵⁵du³³
va²¹ la³⁵ tsɿ³³|ɿ²¹k‘o³³a³⁵zɿ³³dʑu̠³⁵su³³|tsa³³ gɑ³³|
ᴀ⁵⁵ne³³k‘u⁵⁵|go²¹mo²¹|n̥e̠²¹lo³³|n̥e̠²¹lo³³dzɑ³³
go²¹k‘u⁵⁵|xie²¹go²¹|nie²¹lu³³|nie²¹lu³³dzᴀ³³
go²¹k‘ɤ⁵⁵|go²¹mu²¹|ne²¹lo³³|ne²¹lo³³dzᴀ³³
tsu³³k‘ɛr³³|lo²¹go²¹mo²¹|nie²¹lu³³|nie²¹lu³³dzᴀ³³
|ta⁵⁵meŋ²¹|tɕᴇ⁵⁵pᴇ³³|tɕᴇ⁵⁵pᴇ³³t‘o¹³tɿ³³'''
with f.open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|')])
p=291
s='''ŋɔ²¹|ŋɔ²¹ bɤ³³；ŋɔ²¹tɕ‘u³³bɤ³³|si̠²¹ p‘e⁵⁵
ŋᴀ²¹|ŋᴀ²¹bɤ³³|si̠²¹ t‘ᴀ²¹
ŋɒ²¹|ŋɒ²¹bɛ³³|si̠²¹ p‘e⁵⁵
ŋo̠²¹|ŋo̠²¹tɕ‘u³³dɤ³³|si̠²¹ p‘i⁵⁵tɭɑ³³
tsɔ̠²¹ p‘i⁵⁵|tsɔ̠²¹tʂ‘ɯ⁵⁵duɯ²¹|si̠³³ p‘i⁵⁵
ŋgu³³ p‘u⁵⁵|ŋgu³³ p‘u⁵⁵tʂ‘ɤ³³die³³|sɿ³³ p‘u⁵⁵
ŋɯ³³ ʂɑ̠²¹|ʑɒ³³ bo̠²¹|p‘ɛ⁵⁵ t‘i⁵⁵
ŋɒ³³ lɒ²¹|ŋɒ³³lɒ²¹nɒ⁵⁵hɛ²¹|si̠³³ p‘i²¹
tso⁴⁴|tso⁴⁴ duɯ³³|sei³³ p‘i²¹tᴀ³³
tso⁵⁵ts‘o²² 或 tsu⁵⁵lo²²|tso⁵⁵ts‘o²²tʂ‘o²²duɯ²¹|si̠³³ p‘i²¹
vu⁵⁵ p‘i²¹|vu⁵⁵buɯ²² 或 vu⁵⁵du²¹|si³³ p‘i²¹
tsᴀ̠²¹||ɕi¹³ tɛ̠²¹
tɕi⁵⁵ ko⁵⁵|tɕi⁵⁵ko⁵⁵ts‘u²¹duɯ⁴⁴|t‘ɯ⁴⁴ p‘ɯ⁴⁴
biɑ⁵³|biɑ⁵³ bɒ²¹|p‘i⁵³ bɑ⁵³
tʂᴀ³³ p‘ie²¹|tʂᴀ³³ tə²¹|tie³³ p‘ie²¹
ve²¹|ve²¹ʑiɑu²¹|ti²¹p‘i²¹
ŋɛ²¹|ŋɛ²¹k‘u̠¹³guɯ³³|sɿ⁵⁵ pe²¹
ŋɛ²¹|ŋɛ²¹mi³³du²¹|si̠³³ p‘i²¹
ŋuɑ²¹|ŋuɑ²¹tʂ‘u̠⁵⁵gɑ⁵⁵|sɿ̠³³ p‘i²¹
mɑ²¹|mu²¹tɕ‘y⁵⁵sɿ⁵⁵|puɯ³³ p‘iɑ⁵⁵
ŋuɑ⁵³|ŋuɑ⁵³tʂ‘ɿ³³|sɿ̠⁵⁵ p‘æ³³
gɒ³³ lɒ³³|gɒ³³lɒ³³tʂɿ²²dɤ³³|sɿ³³ p‘i²¹
gɔ³⁵ lu̠³³|gɔ³⁵ lu̠³³fu³⁵dɤ³³|sɿ³³ p‘i²¹
tɕᴀ̠²¹p‘ɤ²¹|tɕɤ³³lo³³tʂu⁵⁵dɤ²²|si̠³³p‘ɤ²¹
tsᴀ³³|tsᴀ³³ts‘u⁵⁵tɤ²¹|ɕi̠³³p‘ɤ²¹
tsᴀ³³p‘e²¹|tsᴀ⁵⁵tʂu⁵⁵tɤ²¹|ɕi̠³³p‘e²¹
mo²¹p‘ie²¹|mo̠²¹ts‘u⁵⁵tɤ²¹|ɕi̠³³p‘ie²¹
vᴇ²¹|uɑ²¹ʑɑu²¹|ti̠²¹p‘i̠²¹'''
with f.open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for i,line in enumerate(s.splitlines(),1):w.writerow([p,f'{i:02}',*line.split('|'),''])
