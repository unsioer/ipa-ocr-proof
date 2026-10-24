# coding: utf-8
from pathlib import Path
import csv
ROOT=Path(__file__).absolute().parents[1]
rows={256:'''ṣu³³ tṣu³³|ndz‘ɔ³³ zo³³|nᴀ̠³³ so³³ p‘o⁵⁵|ṣᴀ̠²¹ p‘o⁵⁵
ṣu⁵⁵ tṣu³³|ndz‘ɒ³³ so³³ndz‘ɒ³³|ʔᴀ⁵⁵ lo³³ p‘o⁵⁵|ṣᴀ̠²¹ p‘o⁵⁵
ṣu⁵⁵ tṣu³³|ṣu³³kɒ³³lᴀ̠⁵⁵ku̠³³|nᴀ̠³³ su³³ p‘o⁵⁵|ṣᴀ̠²¹ p‘o⁵⁵
sɪ³³mo̠²¹p‘u⁵⁵|sɪ³³ so³³ zu³³|ni⁵⁵ sɛ²¹ p‘u⁵⁵|ṣɑ̠³³ p‘u⁵⁵
su³³ mɔ²¹la̠¹³ku̠³³|suɪ⁵⁵ so⁵⁵|na⁵⁵ suɪ²¹ p‘u⁵⁵|
su³³p‘e³³mu⁵⁵su¹³|su³³p‘e³³ʑy¹³su¹³|nɤ⁵⁵ su¹³|ṣɑ³³
ṣʅ²¹ mo²¹p‘a²¹|ṣʅ²¹ṣu³³z̠a⁵⁵|ṣaŋ²¹ ni⁵¹|ṣʅ³³ n̥³³
çe³³ tṣi²¹|si⁵⁵ so³³ᴀ²¹nə³³|nɪ²¹|çe³³
sɪ³³ mo⁵⁵p‘u̠ɪ²¹|sɪ³³so⁴⁴p‘u̠ɪ²¹|lo̠²¹³ p‘u̠ɪ²¹|t‘u̠²¹ nɪ⁴⁴
so⁵⁵ mu⁵⁵ p‘o²¹|so⁵⁵so³³ zo²¹|ᴀ²¹çi⁵⁵p‘o²¹|çe̠³³p‘o²¹ 或 lo²¹dz̠i²¹
so⁵⁵ mo⁵⁵ p‘o²¹|so⁵⁵ sʉ³³ zo²¹|ᴀ²¹dz̠ɛ̠²²p‘o²¹|ʉ[?]³³p‘o²¹
||p‘o⁵⁵ lo⁵⁵|t‘o¹³ ni³³
sɪ³⁵sɒ³³muɪ⁵⁵dzɒ⁴⁴|sɪ³⁵sɒ³³puɪ³³dzɒ⁴⁴|dzɷ²¹ k‘ɷ⁴⁴|sa³³k‘e⁴⁴ɒ⁴⁴
||mo²¹ ndz̠i²¹|mo²¹ xɑŋ⁵³
ṣu³³mo̠²¹p‘o²¹|ṣu³³ṣᴀ⁵⁵p‘o²¹|n̠e̠³³ ṣu⁵⁵|t‘ᴀ²¹ n̠i⁵⁵p‘o²¹
||la²¹ lu̥³³ pa²¹|xa²¹ pa²¹
çi⁵⁵ dzu̠³³||lᴀ²¹ lu⁵⁵ po⁵⁵|xɛi⁵⁵ po⁵⁵
tso³³ sə³³p‘o²¹|su⁵⁵dzɑ̠³³zo²¹|lo²¹ lo³³p‘o²¹|çe̠⁵⁵p‘o²¹
ʑᴀ³³ ts‘ɪ⁵⁵||t‘ɑ²¹ lu̥⁵⁵|çi²¹
za³³ tç‘i⁵⁵||lɑ⁵⁵ vu̠⁵⁵|çi²¹ pu²¹
ṣɷ³³ tṣɷ³³|t‘o⁵⁵ z̠i²¹ ɣv̠⁵⁵zɑ³³|t‘o⁵⁵lo³³zɑ³³|lɑ⁵⁵ dz̠ʅ³³
ma⁵⁵mo²¹|dzo⁴⁴zɤ³³|niɛ³³su³³|ṣɛ³³
mḁ⁵⁵ mo²¹|zo¹³ zɤ³³|nɔ³³ su³³|hɛ³³ ga⁵⁵
sɪ³³mo²¹p‘o²¹|sɪ³³sa⁵⁵zo³³|ᴀ³³ma̠²¹ne̠³³su⁵⁵|ʉ[?]ᴀ²¹ni⁵⁵p‘o²¹
çi⁵⁵tsu³³|su³³sᴀ⁵⁵zo³³|nie³³su⁵⁵|çe̠³³t‘ᴀ²¹n̠i⁵⁵
ço⁵⁵tṣu³³|ṣu³³sᴀ⁵⁵z̠o³³|nie³³su⁵⁵|çe̠³³ᴀ²¹vu⁵⁵
çi⁵⁵dzu³³p‘o²¹|su³³sᴀ⁵⁵zo³³|nᴀ³³su⁵⁵|t‘ᴀ²¹n̠i⁵⁵p‘o²¹
t‘i²¹u²¹tsu³³a³³pa²¹|t‘i²¹u²¹dzu⁵⁵a²¹pa²¹|la²¹lo³³pa²¹|xa²¹pa²¹'''}
def save(batch,pages):
    p=ROOT/f'data/ocr/{batch}_visual_readings.tsv'
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
        for n in pages:
            lines=rows[n].splitlines();assert len(lines)==28,(n,len(lines))
            for r,line in enumerate(lines,1):
                cells=line.split('|');assert len(cells) in (3,4)
                w.writerow([n,f'{r:02}']+cells+['']*(4-len(cells)))
if __name__=='__main__':save('C233_236',[256])

