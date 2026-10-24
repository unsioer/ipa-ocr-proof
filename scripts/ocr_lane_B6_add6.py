# coding: utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_B6_readings2.py');s=p.read_text(encoding='utf-8');s=s.replace('with P.open',"rows[275]="+repr('''zo³³|zo³³ɣo³³|zo³³tɕo⁵⁵
zo³³|zo³³ɣo³³|zo³³tɕo⁵⁵
zo³³|zo³³ɣɒ³³|zo³³tʂo⁵⁵
zu³³|zu³³ɣε³³|zu³³ṇ⁵⁵lɣ³³
zu³³|zu³³ɣə³³|zu³³tʂɔ̠¹³
zu³³|zu³³ɣe³³|zu³³tɕu⁵⁵
za̠²¹|za̠²¹ʔə̠²¹|ṇ²¹gɒ³³
zɒ²¹|zɒ²¹ʑε²¹mɑ³³|zɒ²¹ɬɪ³³mɑ³³
zɪ³³|zɪ³³ɣær³³|zɪ³³ɬɪ³³
zo²¹|zo²¹ɣᴀ²¹|zo²¹li̠³³
zo²¹|zo²¹ɣε²¹|zo²¹nuɯ³³ni²¹nuɯ⁵⁵p‘o²¹
zo¹³|zo¹³ʑi¹³|zo¹³le¹³
zɒ⁴⁴|zɒ⁴⁴ʑi⁴⁴ɒ⁴⁴|
sɑŋ⁵³pɔ¹³ɔ⁴⁴|sɑŋ⁵³pɔ¹³ɔ⁴⁴du⁴⁴|ɔ⁴⁴
ʑo³³|ʑo³³ɣer³³|ʑo³³ɬi³³
zɑ²¹|zɑ²¹ʑe²¹|zɑ²¹
zo²¹|zo²¹ɣε⁵³|zo²¹lεi⁵⁵
zo²¹|zo²¹kε̠³³vε²¹|a³³li̠³³p‘o²¹
zu²¹|zu²¹uɑ²¹|gu⁵⁵dʑʅ²¹
zu²¹|zu²¹ɣuɑ²¹|zu²¹lau²¹ə⁵⁵
zɑ³³|zɑ³³ɣæ³³|zɑ³³li³³
zɣ³³|zɣ³³zɪ³³|
zɣ³³|zɣ³³ʑi³³|zɣ³³ka⁵⁵
zo³³|zo³³ɣε³³|zo³³dʑᴀ̠²¹
zo³³|zo³³ɣε³³|zo³³ɬi̠³³
ʑo³³|zo³³ɣε³³|ʑo³³ɬi̠³³
zo³³|zo³³ɣεr³³|zo³³εr⁵⁵
zɑ²¹|dʑʅ⁵⁵ɣu⁵⁵|dʑʅ⁵⁵li̠³³''')+'\nwith P.open');p.write_text(s,encoding='utf-8')
