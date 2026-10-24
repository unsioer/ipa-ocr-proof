# -*- coding: utf-8 -*-
from pathlib import Path
import csv
blocks={451:'''fə³³|li̱²¹|ts‘ɯ̱²¹
fə³³|li̱²¹|ts‘ɯ̱²¹
fɣ³³||ts‘ɤ̱²¹
fi³³|li̱³³|n̪ɑ̱³³
fi⁵⁵|li̱³³|nu̱³³
fe³³pɪ¹³|(k‘e²¹) z̪e³³|ts‘ɣ³³
lo⁵¹|zɔ̱⁵¹|n̥⁵⁵
dz̪ɣ³³fi³³|t‘ε²¹|n̪e³³
fi⁴⁴|z̪ᴀo̱²¹³|n̪ᴀ³³
vi³³|tʂo³³ 或 ɬi̱³³|ne̱³³
vi³³|li²²|n̪ɪ³³
nde⁵⁵biᴀ¹³|(ᴀ³³pi⁵⁵) li̱⁵⁵|n̪ᴀ¹³
vɪ³⁵|ts‘o²¹|ni̱⁵⁵
via²¹|lui⁴⁴|ni⁵³
fə⁵⁵|li̱³³|n̪i̱²¹
ʔɯ²¹|ḻ³³|ts‘ɭ³³
|zɭ⁵⁵|dz̪ε²¹
vi̱³³|li̱³³|ts‘ɿ̱³³
p‘ia²¹|tʂɑ⁵⁵|ts‘u̱³³
liau⁵⁵ 或 bɯ³³|li̱³³|ts‘u̱³³
p‘ɣ⁵³|zɔ³³|n̪i̱⁵⁵
fi³³|lɪ³³|ts‘ɿ̱³³
fi³³|z̪u̱³³|ts‘ɿ̱³³
fɣ⁵⁵|li̱³³|tɯ³³
fɣ⁵⁵|li̱³³|n̪i̱³³ 或 tɯ̱³³
fɣ⁵⁵|li̱³³|tu̱³³
fie⁵⁵|li³³|bu³³
lo³³|zɑu⁵⁵|tso³³''',452:'''su̱²¹; hə̱²¹|kə̱⁵⁵|kə̱⁵⁵|tɕ‘u³³
nu̱²¹|kə̱⁵⁵|kə̱⁵⁵|tɕ‘u³³
ɦ‘e̱²¹|le̱⁵⁵|kə̱⁵⁵|tɕɤ̱⁵⁵
sɪ³³|ɣɯ³³|kε³³|tʂɿ³³
xi³³|kə̱¹³|kə̱¹³|tʂ‘ɯ⁵⁵
(mo²¹pɪ²¹) xɪ²¹|tu⁵⁵|ke¹³|ndo¹³
fṵ⁵¹|kε⁵⁵|kε⁵⁵|du³³
xɯ³³|kɒ⁵⁵|kɒ⁵⁵|tʂi⁵⁵
hɯ³³|kær⁵⁵|kær³³|z̪ə²¹³
si̱³³|kᴀ̱⁵⁵|kᴀ̱⁵⁵|tʂi̱⁵⁵
su̱³³|ts‘u⁵⁵|kᴀ⁵⁵|tʂ‘ɯ̱⁵⁵
mi̱⁵⁵|(ᴀ³³dɣ³³) lu⁵⁵|kᴀ¹³|(mi¹³k‘ɣ²¹) tsɪ¹³
çi̱⁵⁵|ke⁵⁵|tsu⁵⁵|du̱²¹
ŋui¹³|ki³³i²¹|da⁴⁴|daŋ¹³
fu̱³³|kε̱²¹|kε̱²¹|dᴀ²¹
ts‘a³³|ca²¹|ca²¹|du⁵⁵
ny⁵⁵sɪ³³||vu³³|dᴀ¹³
xu̱²¹|ka̱⁵⁵ 或 tsu⁵⁵|xu̱²¹|tʂ‘ɭ²¹
sṵ³³|tɕya²¹|tɕya²¹|dɑ⁵⁵
hu̱³³|k‘əu⁵⁵|kua²¹|dɑ⁵⁵
|ɣω³³|mi⁵⁵|do²¹
sɪ³³|ŋua⁵⁵|pi⁵⁵|do³³
çɪ̱³³|pi⁵⁵|pi⁵⁵|do³³
xɯ³³|kɣ³³|pu⁵⁵|dᴀ²¹
fu̱³³ 或 sɪ³³|ka̱²¹|ka̱²¹|dᴀ²¹
|kε̱²¹|kε̱²¹|dᴀ²¹
fu³³|kεr²¹|kεr²¹|dɒ²¹
ny³³|kṵ²¹|vü⁵⁵|du⁵⁵'''}
with Path('data/ocr/D426_429_visual_readings.tsv').open('a',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for page,block in blocks.items():
  for r,line in enumerate(block.splitlines(),1):
   vals=line.split('|');w.writerow([page,f'{r:02}',*vals,*(['']*(4-len(vals)))])
