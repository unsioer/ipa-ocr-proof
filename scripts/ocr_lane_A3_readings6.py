# -*- coding: utf-8 -*-
import csv
from pathlib import Path
s='''lᴀ̠⁵⁵|lᴀ̠⁵⁵p‘ᴀ³³lᴀ̠⁵⁵kɔ³³|lᴀ̠⁵⁵k‘ǫ²¹
lᴀ̠⁵⁵|lᴀ̠⁵⁵p‘ᴀ³³|lᴀ̠⁵⁵k‘ǫ²¹
lᴀ̠⁵⁵p‘ᴀ³³||lᴀ̠⁵⁵k‘ɒ²¹
lɑ̠²¹|lɑ̠²¹|lɑ̠²¹ k‘ɛ⁵⁵
la̠¹³|la̠¹³ t‘ɔ⁵⁵|la̠¹³ nɔ³³
lɑ¹³|lɑ¹³ ko⁵⁵|lɑ¹³ nu³³
le⁵⁵|le⁵⁵ ku³³|le⁵⁵ k‘ə³³
le̠²¹|le̠²¹ p‘e³³|le̠²¹ tɕ‘ɛ̠²¹
lᴀ⁵⁵|lᴀ⁵⁵ ko³³|lᴀ⁵⁵ lɯ³³
le̠²¹ pu⁵⁵ 或 le̠²¹|lo̠²¹ te̠³³|le̠²¹ k‘ᴀ³³
lɪ̠²¹|lɪ̠²¹ p‘ɪ̠²¹|lɪ̠²¹ p‘ɪ̠²¹ k‘ɛ²²
lo⁵⁵|lo⁵⁵ t‘ɛ̠²¹|lo⁵⁵ hu̠²¹
la⁴⁴ puɯ⁵⁵|la⁴⁴ ba²¹ mɒ³³|la⁴⁴ li³³ mɒ³³
lɔ⁴⁴|lɔ⁴⁴ lɛ⁵³|lɔ⁴⁴ doŋ¹³
lie̠²¹|lie̠²¹ p‘ie²¹|lie̠²¹ bu²¹
lɪ²¹p‘ɪ³³|lɪ²¹ bɑ²¹ tʂ‘ɑ⁵⁵|lɪ̠³³ to³³ ca³³
lᴀ⁵⁵ p‘ɛi⁵⁵|lei⁵⁵t‘ᴀ²¹kᴀ¹³|
le̠²¹ vuɯ²¹|lo̠²¹ kɑ³³ t‘ɑ³³|le̠²¹ no̠³³ p‘ɛ³³
lɛ̠²¹ p‘ɛ̠³³|lᴀ̠²¹ kɑ⁵⁵ piɑ²¹|lᴀ̠²¹ kɑ⁵⁵ me⁵⁵
la²¹ p‘a³³|la²¹ kɑ⁵⁵|la²¹ p‘a³³ ka⁵⁵ ta²¹
le³³|le³³ p‘e³³|le⁵⁵p‘e³³kɑ³³dɤ²¹
li⁵⁵|li⁵⁵ vɒ³³|li⁵⁵ pu²¹ tɤ²¹
lo⁵⁵|lo⁵⁵ bu³³|lo⁵⁵ bu³³ kɤ²¹ tɤ²¹
le̠²¹|le̠²¹kᴀ⁵⁵|le̠²¹ne³³
lie̠²¹|lie̠²¹p‘ie²¹|lie̠²¹bu²¹
lie̠²¹|lie̠²¹p‘e̠³³|no⁵⁵p‘e⁵⁵
lᴀ̠²¹|lᴀ̠²¹ɬe⁵⁵|lᴀ̠²¹t‘ie⁵⁵k‘ɛr²¹
li̠²¹p‘i³³||'''
with Path('data/ocr/C181_184_visual_readings.tsv').open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for i,l in enumerate(s.splitlines(),1):w.writerow([205,i]+l.split('|')+[''])
