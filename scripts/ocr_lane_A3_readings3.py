# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''no³³ mo³³ pu³³|no³³ mo³³ nɛ⁵⁵|no²¹ pɔ³³|no²¹ pɔ³³ ɬu²¹
no³³ mo³³ ku³³|no³³ nɛ⁵⁵|no²¹ pɔ³³|no²¹ pɔ³³ ɬu³³
no³³ no³³ tʂo̠²¹||no²¹ pɒ³³ p‘ᴀ̠⁵⁵|no²¹ pɒ³³ ɬu³³
|no³³ bɪ²¹ nɪ²¹|no³³ po²¹|
nɔ⁵⁵ ɣɯ³³|nɔ⁵⁵ ʔɯ³³|no³³ po⁵⁵|no³³ ɬɔ⁵⁵
no³³ ku⁵⁵|nɔ²¹ bɪ²¹ mo³³|lo²¹ po¹³|lo²¹ po¹³ du¹³
nɒ̠³³ dzo̠⁵⁵|nɒ̠³³ bɯ³³ tʂ‘ɯ̠³³|na²¹ pu̠³³|na²¹pu̠³³ne⁵¹du¹³
nɒ³³ tɒ³³ mɑ³³|nɒ³³ pɪ³³ o⁵⁵ qo³³|nɒ⁵⁵ po³³|nɒ⁵⁵ pu⁵⁵ ne̠³³
nu⁴⁴ dzɪ³³|nu⁴⁴ sӕr⁴⁴|no⁴⁴ po⁴⁴|no⁴⁴ po⁴⁴ ɬo̠²¹³
no³³ tʂɛ²² ɣɯ²¹|no³³ bo̠²¹ o⁵⁵ duɯ³³|no³³ pᴀ³³|no³³ pᴀ³³ ne̠³³bᴀ⁵⁵
nu̠³³ qɯ²¹ tʂo²²|nu̠³³ bu̠²¹ɪ⁵⁵ tɛ³³|no⁵⁵ pu̠³³|no⁵⁵ pu̠³³ po⁵⁵
nu⁵⁵ dʑi¹³|nu⁵⁵ ku⁵⁵ pɛ¹³|nɒ³³ pɒ³³|nɒ³³ pɒ³³ dɤ¹³
nɒ³³ gu²¹|nɒ³³ mɒ³³ ʔɪ⁵⁵ puɯ³³|na⁵⁵ ko⁵⁵|na⁵⁵ duɯ⁴⁴
tʂoŋ⁵³ doŋ¹³|tʂoŋ⁵³ tʂɔ¹³|lkɑŋ⁵³|lkɑŋ⁵³ tʂu̠²¹
no⁵⁵ bu²¹|no⁵⁵ ko̠²¹ tɕ‘e⁵⁵|lo⁵⁵ pᴀ⁵⁵ p‘ie̠²¹|lo⁵⁵ pᴀ⁵⁵ tʂʅ⁵⁵
ʔnɑ⁵⁵k‘u̠³³dzo̠²¹tsɪ̠²¹|ʔnɑ⁵⁵k‘u̠³³m̠³³puɯ²¹|ʔnɑ²¹pu⁵⁵|ʔnɑ²¹pu⁵⁵k‘u⁵⁵du̠⁵⁵
|nu̠⁵⁵ ṃ²¹ dy³³|nᴀ³³pᴀ³³|nᴀ³³pᴀ³³ k‘u̠³³mei⁵⁵
no̠³³ vu²¹ dzɑ²¹|no̠³³bi̠³³mɪ²¹dzo²¹|no⁵⁵ pɑ³³|no⁵⁵ k‘u³³
|nu̠⁵⁵ tʂ‘u̠⁵⁵ ŋ²¹gɑ²¹|nu²¹ pɪ⁵⁵|nu²¹ pɪ⁵⁵ tʂ‘ʅ⁵⁵ du̠⁵⁵
nu⁵⁵k‘u̠⁵⁵kɑ⁵⁵pɑ⁵⁵|nu⁵⁵k‘u⁵⁵tɕɑn³³tɕɑn³³|nu²¹ pa⁵⁵ ti̠³³|nu²¹ k‘u̠⁵⁵
|nɑ³³ tsv̩⁵³ dzɑ̰⁵⁵|nɑ³³ pɑ⁵⁵|nɑ²¹po³³ kv̩³³
na²¹ bi⁵⁵ pu²¹ tɤ²¹|na³³ dz‘u⁴⁴|na²¹ po³³|na²¹ po³³du⁴⁴du³³
nḁ³³ ɣo³³|nḁ³³ dzu³⁵|nḁ²¹ po³³|nḁ²¹ po³³ dʑu̠³⁵dʑu̠³³
no⁵⁵dzu̠²¹|no⁵⁵tɕ‘e⁵⁵|lo⁵⁵pa⁵⁵|lo⁵⁵pa⁵⁵du³³
no⁵⁵dzu³³|no⁵⁵bɤ̠²¹tɕ‘e⁵⁵|lo⁵⁵pᴀ⁵⁵|lo⁵⁵pᴀ⁵⁵tɤ²¹
no⁵⁵tɕɛ̠²¹|no⁵⁵bu²¹|lo⁵⁵pᴀ⁵⁵|lo⁵⁵tɤ²¹
no⁵⁵tsɛr²¹|no⁵⁵bɤ̠²¹|lo⁵⁵pᴀ⁵⁵|lo⁵⁵pᴀ⁵⁵tɤ²¹
nɑ⁵⁵k‘u̠³³dzo²¹|nɑ⁵⁵k‘u̠³³ʔu²¹dy⁵⁵|nɑ²¹pu⁵⁵|nɑ²¹pu⁵⁵'''
with Path('data/ocr/C173_176_visual_readings.tsv').open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([198,i]+l.split('|'))
