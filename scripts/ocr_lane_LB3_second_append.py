# -*- coding: utf-8 -*-
import csv
from pathlib import Path
rows={467:'''pu⁵⁵|lɣ̠⁵⁵|t‘u²¹
pu⁵⁵|lɣ̠⁵⁵|t‘u²¹
by⁵⁵|le̠⁵⁵|le̠⁵⁵
pu⁵⁵|ly̠²¹|ly̠²¹
bɯ⁵⁵|lə̠¹³|lə̠¹³
bi⁵⁵|dɣ³³|t‘u¹³
lo̠²¹|də²¹ 或 tʂuə³³|lɯ̠²¹
bu⁵⁵|li²¹|li²¹
bɯ̠²¹|lə⁵⁵|lə⁵⁵
pu⁵⁵|ɬo̠²¹|ɬo̠²¹
pu⁵⁵|lɯ̠²¹|lɯ̠²¹
bɣ̠²¹|çi̠³³|çi̠³³
pu⁵⁵|bu³⁵|lo⁴⁴
pi⁴⁴|lui⁴⁴|lui⁴⁴
bu²¹|lə̠²¹|lo⁵⁵
vi²¹|lø²¹|lø²¹ 或 t‘u̠⁵⁵
dzɪ²¹|dy²¹|t‘u̠¹³
pɯ⁵⁵|lə̠²¹|vɑ³³
bu̠²¹|du̠²¹|ʂʅ²¹
pe⁵⁵mɑ²¹|bu̠²¹|tsuɑŋ⁵⁵
my⁵³|t‘y̠⁵⁵|(t‘y³³) dzʅ⁵³
pu⁴⁴|vu³³|g‘a³³
pi²¹|dʑi̠³³|sɪ³³
gɯ³³|lɣ̠²¹|
gɣ³³|lɣ̠²¹|
lu⁵⁵|lɣ̠²¹|
lɣ̠²¹|lɣ̠²¹|
tsuɑŋ³³|t‘u̠⁵⁵|''',468:'''te̠⁵⁵|lɯ⁵⁵|le̠²¹|le̠²¹
|kɔ³³dᴀ⁵⁵|kɔ³³ŋə⁵⁵|le̠²¹
|le²¹|nə⁵⁵|nə̠⁵⁵
|t‘i⁵⁵|lɛ²¹|lɛ²¹
t‘ə³³|bə⁵⁵|lə̠²¹|lə̠²¹
|pɪ³³ti¹³|ndɑ¹³|dy²¹lɣ²¹bu³³
nə⁵⁵|do̠²¹|le³³|le³³
ɬɛ⁵⁵|do²¹|ɬɪ²¹|ɬɪ²¹
ɬo³³|də̠²¹³|lær̠²¹|lær̠²¹
lᴀ⁵⁵|ko⁵⁵bo²¹ 或 do²¹po⁵⁵|lɛ³³|ɬᴀ̠²¹
po²²|kuᴀ̃³³|lɛ²²|lɛ²²
ŋᴀ̠³³|dᴀ¹³|nᴀ¹³|nᴀ¹³
ŋa⁵⁵|dɪ⁴⁴çi³³|ne¹³|ne¹³ (kɷ⁵⁵)
tɕi¹³çɑn¹³|kɔ⁴⁴|lu¹³|lu¹³
ɣᴀ³³|bo³³|pu̠³³|pu̠³³
|ʔly³³tsɪ²¹|ʔly³³|ʔnu̠²¹ca²¹ti⁵⁵ʔnu̠²¹ca²¹ta²¹pi⁵⁵
ᴀn³³|ly²¹|kun³³|kun³³
nɑ⁵⁵|ts‘ɑ̠²¹pɯ⁵⁵|xa̠²¹mi̠³³|ŋɑ⁵⁵mi̠³³
|ly²¹|lu̠³³|lu̠³³
ŋan³³|tu⁵⁵ (lə²¹)|hua²¹|bu²¹lu²¹hua²¹
|dæ⁵⁵|kui³³|kui³³
lɪ³³|hi⁵⁵tɕ‘i³³|li²¹li²¹b‘o³³|b‘o³³
tsɪ³³|va⁵⁵dʑi²¹|li²¹li²¹bo³³|po²¹
|by³³|pu³³|lɯ³³
|dzɪ²¹|pu³³|lɯ³³
|by³³|lu³³|lu³³
|by³³|ly³³|ly³³
|ly²¹||'''}
with Path('data/ocr/D442_445_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for n,txt in rows.items():
  for r,line in enumerate(txt.splitlines(),1):w.writerow([n,f'{r:02}']+line.split('|')+([''] if n==467 else []))
