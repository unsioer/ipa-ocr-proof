# -*- coding: utf-8 -*-
import csv
from pathlib import Path
readings={230:'''tɕ‘i̠²¹|no²¹ n̠dz̠‘ɔ³³|ɦi⁵⁵no²¹|ts‘ɯ⁵⁵ no²¹
tɕ‘i̠²¹|no²¹tɕ‘i²¹(ts‘o³³)|ɦi̠⁵⁵no²¹|ts‘ɪ⁵⁵ no²¹
|no²¹|ɣo⁵⁵pe³³ no²¹|ts‘ɣ⁵⁵no²¹
tɕ‘i²¹|nu²¹|ɦi²¹mu⁵⁵nu²¹|ts‘ɪ⁵⁵pu̠ɯ̠²¹nu²¹
dz̠a̠³³|nu²¹|hi̠¹³ nu²¹|ts‘ɯ⁵⁵nu²¹
k‘ɪ³³|no¹³|de²¹ŋgo³³no¹³|ts‘y³³no¹³
ʔə̠²¹pu̠ɯ̠³³ʔa̠⁵⁵|nᴅ³³ dz̠u³³|ṇ⁵¹tu̠³³ nᴅ³³|
nᴅ³³ pɪ²¹|nᴅ³³|hɪ²¹nᴅ³³|p‘i³³fɪ⁵⁵nᴅ³³
ᴀ²²bæ⁴⁴ʔu⁴⁴|ʂᴀ³³ zo̠²¹|hi̠²¹³ nu̠²¹³|ts‘ɪ̠²¹po²¹ nu̠²¹³
tɕ‘i̠³³ no³³|no²² go²¹|xi̠²¹ mo³³ no²²|ts‘i³³ pu³³no⁴⁴
no²² tɕ‘i²²|no²²|tu²¹ tsi²² no²²|ts‘u⁵⁵pu̠ɯ̠²¹ no²²
dɣ⁵⁵ pᴀ¹³ tɕ‘u⁵⁵|no³³|ɣo⁵⁵ bɛ̠²¹ no³³|ts‘ɛ̠²¹ k‘u̠³³ no³³
ʔa³³ pe⁵⁵pe⁵⁵|dzuɯ²¹mᴅ⁴⁴sᴅ³³|ɣo³⁵ nᴅ²¹|tɕ‘e⁴⁴ po⁵⁵ nᴅ²¹
|||
mi⁵⁵ xiɛ̃²¹|no²¹ dz̠ᴀ²¹|xiɛ̃²¹ no²¹|tʂ‘ʅ²¹mo²¹po³³no²¹
nɑ⁵⁵ pa²¹ p‘ɣ̠³³|nɑ⁵⁵dø²¹gu⁵⁵dø²¹|hi̠²¹ nɑ⁵⁵|
|no³³ dy⁵⁵|xei⁵⁵ṃ¹³ ku⁵⁵no³³|
p‘i̠³³ pe³³|no³³|xi̠²¹mo³³no³³|dz̠u³³ne²¹
pɛ²¹ tsi²¹ tɛ²¹|nu⁵⁵|hi̠²¹ mu³³ nu⁵⁵|bu̠²¹ mu³³ nu⁵⁵
|tɕi¹³ pin⁵⁵|hə¹³mu³³ nu⁵⁵|fe⁵⁵ nu⁵⁵
nɑ²¹ p‘i⁵⁵||hɪ³³ nɑ²¹|sɪ⁵³mv̠⁵⁵nɑ²¹
k‘uɛ³³|na³³ g‘o³³|vi²¹ mo²¹ na³¹|ts‘ɪ²¹ na³³
vɪ⁵⁵ z̠i³³|na³³ ʂɣ³³|hi⁵⁵ na³³|ts‘ɪ²¹ na³³
tɕᴀ⁵⁵tɕ‘i⁵⁵|no²¹li³³|xi²¹no²¹|ts‘ʅ²¹pɣ̠³³mo²¹
mi⁵⁵xie²¹|no²¹so³³|ᴀ²¹pie⁵⁵dɯ³³dɣ̠²¹|ts‘ɪ²¹mu²¹pɣ²¹ɬᴀ²¹
mi⁵⁵xe̠²¹|no²¹li³³|xe̠²¹no²¹|tʂ‘ʅ²¹mo²¹pɣ²¹no²¹
mi⁵⁵xie²¹tɕi³³|no²¹tsᴀ²¹nᴀ²¹|ᴀ²¹pie⁵⁵no²¹|ts‘ɪ²¹no²¹
nɑ⁵⁵pa²¹p‘ɯ³³|nɑ⁵⁵tʂ‘ʅ²¹||''',231:'''ɣo̠⁵⁵ ndz̠‘o²¹|no²¹ t‘e³³|nu³³
tɕe̠²¹ dzo²¹|no²¹ t‘e³³ du̠²¹|nu³³
ɣo⁵⁵ pe³³ ko̠²¹|no²¹ t‘e³³|nu³³
ʔɑ³³ bi³³ zɑ̠²¹||
pɔ⁵⁵lu⁵⁵|ʂa³³ tsɯ³³|ts‘o²¹ nuɯ⁵⁵
lie²¹ pu³³ dɑ³³||lɪ⁵⁵
ʔa⁵⁵||ṃ²¹ʂʅ⁵¹mᴅ³³ ʔə̠²¹
ɬə²¹nɑ³³tɬɯ²¹|z̠o³³si²¹qo⁵⁵mɑ³³t‘u̠³³|le⁵⁵
ᴀ²² pei³³ lᴀo⁴⁴||mei⁴⁴ pᴀo⁴⁴
ɣo²¹po³³tʂo²²|ni³³t‘i²²|no³³ dzɪ²¹
ᴀ²¹puɯ³³xu²²|ᴀ⁵⁵gɛ²¹du²²|no³³ pᴀ²²
ɣo⁵⁵ bɛ̠²¹ zo⁵⁵|sᴀ⁵⁵ sᴀ⁵⁵|nɣ³³ du⁵⁵
ɣω³⁵te³³te³³|ʔᴅ³³tɯ³³tɯ³³|ʔᴅ⁵⁵ni²¹də²²
||
ᴀ²¹pie⁵⁵ nə⁵⁵|z̠e³³ ɕe³³ du³³|tʂ‘ᴀ²¹ nu⁵⁵
toŋ³³ li⁵⁵|nɑ⁵⁵ do³³ sɪ³³|
xei⁵⁵ xy⁵⁵||
si̠³³ no³³|no³³ ti³³|le̠³³ dzi²¹
hi̠²¹ gᴀ²¹||gua²¹ li²¹
tɕ‘i²¹ z̠i⁵⁵ xo³³||mia³³ le²¹
dɑ²¹ li³³|ɕi³³z̠i²¹dz̠i²¹dω³³|tɣ⁵⁵nɑ²¹fω³³
pie³³|ma⁵⁵ ma³³dᴅ³³|na³³ di⁵⁵
vɪ⁵⁵ z̠ɪ³³|va³³ gɣ²¹|a²¹ bo²¹
ɣo²¹pe⁵⁵fa³³|ᴀ³³gɛ³³du³³|ts‘a³³dzo³³
ᴀ²¹pie⁵⁵fu̠³³|z̠e³³ɕi³³zo³³du³³|ts‘ᴀ²¹nuɯ⁵⁵
ᴀ³³pe⁵⁵nɣ⁵⁵|z̠e³³bi⁵⁵bi⁵⁵|ts‘ɛ³³dzo³³
ᴀ²¹pie⁵⁵n̠i⁵⁵fu³³|zᴀ³³sᴀ³³|ts‘ᴀ²¹nɣ⁵⁵
ɕi²¹py⁵⁵toŋ³³|ʂa³³tsɪ³³|'''}
with Path('data/ocr/C205_208_visual_readings.tsv').open('a',encoding='utf-8',newline='') as o:
 w=csv.writer(o,delimiter='\t')
 for page,s in readings.items():
  for i,l in enumerate(s.splitlines(),1):w.writerow([page,i]+(l.split('|')+['']*4)[:4])
