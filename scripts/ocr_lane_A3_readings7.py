# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''lᴀ̠⁵⁵ kɔ³³|lᴀ̠⁵⁵ tsi̠³³；ᴀ̠⁵⁵ŋə²¹pɔ²¹|lᴀ̠⁵⁵ tsi⁵⁵|lᴀ̠⁵⁵ mi³³
lᴀ̠⁵⁵ kᴀ³³|lᴀ̠⁵⁵ tsi̠³³|lᴀ̠⁵⁵ tsi̠³³|lᴀ̠⁵⁵ mi³³
lᴀ̠⁵⁵ kɒ³³||lᴀ̠⁵⁵mi³³ tsi⁵⁵|lᴀ̠⁵⁵ mi³³
lɑ̠²¹ k‘o³³||lɑ̠²¹ tsi³³|
la̠¹³ go⁵⁵|la̠¹³ tsi̠³³|la̠¹³ tsi³³|la̠¹³ mi³³
lɑ¹³ ko⁵⁵|lɑ¹³ tsɪ¹³|lɑ¹³ tsɪ¹³|lɑ¹³mi³³
le⁵⁵ ku³³ tu³³|le⁵⁵ ɣo⁵⁵|le⁵⁵ tʂʅ⁵⁵|le⁵⁵ tə⁵⁵
le̠²¹ qo³³|le̠²¹ lɒ³³ zɒ²¹|le̠²¹ tsi⁵⁵|le̠²¹ ni⁵⁵
lᴀ⁵⁵ nɪ³³|lᴀ⁵⁵ tsei⁵⁵|lᴀ⁵⁵ kuᴀ̃³³ tɕɪ̠²¹|lᴀ⁵⁵ t‘ɯ̠²¹
le̠²¹ ku³³|le̠²¹ tsi̠⁵⁵|le̠²¹ tsi̠⁵⁵|le̠²¹ nu̠⁵⁵ duɯ²¹
lɪ̣²¹ kɯ³³k‘o²¹|lɪ²¹ tsi⁵⁵|lɪ̠²¹ tsi⁵⁵|lɪ̠²¹ nɪ⁵⁵ do²¹
lo⁵⁵ kɒ³³|lo⁵⁵ bᴀ̠²¹ nɛ³³|lo⁵⁵ tsɛ¹³|
la⁴⁴ kuɯ³³ mɒ³³|la⁴⁴ tɕ‘i̠⁴⁴|la⁴⁴ tɕ‘i̠⁴⁴|la⁴⁴ vu⁵⁵di²¹
lɔ⁴⁴ tʂu̠¹³|lɔ⁴⁴ boŋ⁴⁴|lɔ⁴⁴ boŋ⁴⁴|lɔ⁴⁴ koŋ²²
lie̠²¹ŋu³³ kᴀ⁵⁵|lie̠²¹ler²¹ tsɪ̠²¹|lie̠²¹ tsɪ̠²¹|lie̠²¹n̰i³³ mer³³
lɪ̠²¹ da²¹ ʔɪ̠³³|lɪ̠²¹ tsɪ²¹|lɪ̠²¹ tsɪ²¹|lɪ²¹ wɑ²¹ tsɪ²¹
lei⁵⁵ tᴀ²¹ kᴀ³³|lᴀ⁵⁵ p‘ɛi⁵⁵ᴀ³³kɛi³³|lᴀ⁵⁵ p‘ɛi⁵⁵ tsɪ⁵⁵|
le̠²¹ kɑ³³ t‘ɑ³³|le̠²¹ tsi̠⁵⁵|le̠²¹ tsi̠⁵⁵|le̠³³ ni⁵⁵ mɛ³³
lᴀ̠²¹ kɑ⁵⁵ lɑ⁵⁵|lᴀ̠²¹ tsɪ̠²¹|lᴀ̠²¹ tsi̠²¹|lᴀ̠²¹ vu²¹
la²¹ kɑ⁵⁵||la²¹p‘a³³knɑŋ³³tɕe¹³|la²¹ go²¹
le³³ kɔ̠⁴⁴|le⁴⁴ n̰i³³ zɑ³³ ki⁵⁵|le³³ tsɪ⁵³|le³³ tsɪ⁵³
li⁵⁵ vo³³ pu³³|li⁵⁵ tsɪ̠⁵⁵|li⁵⁵ tsɪ̠⁵⁵|li⁵⁵ tsɪ³³
lo⁵⁵ɪ²¹ mo²¹|lo⁵⁵ tsɪ̠³³|lo⁵⁵ tsʅ³³|lo⁵⁵ tsɪ̠³³
le̠²¹kᴀ⁵⁵|le̠²¹tsi̠²¹|le̠²¹ɣɯ³³tɕi̠²¹|le̠²¹ŋɤ̠²¹
lie̠²¹kᴀ⁵⁵|lie̠²¹lɛ²¹|lie̠²¹tsɯ³³tɕi̠²¹|lie̠²¹lᴀ⁵⁵gu̠²¹
lie̠²¹t‘ᴀ²¹|||
lᴀ̠²¹ŋu³³kᴀ⁵⁵|lᴀ̠²¹lɛr²¹tɕi̠²¹|lᴀ̠²¹ɣɤ³³tɕi̠²¹|lᴀ̠²¹lᴀ⁵⁵gu̠²¹
li̠²¹to³³||li̠²¹tsɪ²¹|'''
with Path('data/ocr/C181_184_visual_readings.tsv').open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([206,i]+l.split('|'))
