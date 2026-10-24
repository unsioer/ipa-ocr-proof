# coding: utf-8
import csv
from pathlib import Path
P=Path('data/ocr/C249_252_visual_readings.tsv')
rows={272:'''ᴀ⁵⁵zo³³tɕ‘i⁵⁵|ᴀ⁵⁵n̥i³³zo³³|ᴀ⁵⁵n̥i³³zo³³|ᴀ⁵⁵n̥e²¹zo³³
tᴀ²¹mu²¹n̥o³³|ʔᴀ³³mu³³|n̥i²¹mᴀ⁵⁵|n̥i²¹mᴀ⁵⁵
ᴀ⁵⁵k‘ᴀ³³|ᴀ⁵⁵n̥i³³zo³³|ᴀ⁵⁵k‘ᴀ³³|ᴀ⁵⁵k‘ᴀ³³
fo³³nε³³|vi̠²¹so̠²¹ɣɯ²¹|ni⁵⁵so̠²¹ɣɯ²¹|nɪ̠²¹k‘ɑ³³
ku⁵⁵zu³³mɑ²¹ɬo¹³|ni⁵⁵zu³³|ni²¹nɔ⁵⁵sɔ¹³ɣu̠²¹|ku⁵⁵zu³³或pə³³lə³³
n̥e²¹bɑ³³tɕ‘i⁵⁵|||n̥e²¹bɑ³³
nie³³k‘a⁵¹k‘u̠²¹me³³le⁵⁵|ʔa̠²¹mu⁵¹|nie³³k‘a⁵¹ʂa⁵¹fu̠⁵⁵|nie³³k‘a⁵¹
kɪ³³mɑ³³n̥i⁵⁵|sɒ⁵⁵ɣɣ³³|ɣɣ²¹nu²¹|nε̠²¹ko̠³³
dzo³³n̥ær⁴⁴|suɯ⁵⁵ɣɯ³³|ku̠²¹ʑɪ⁵⁵p‘u³³|n̥ɪ²¹k‘ᴀ³³
ni²¹tɕ‘e̠²¹mᴀ²¹le̠⁵⁵|ᴀ⁵⁵mu²¹si⁵⁵ɣɯ³³|kuɯ⁵⁵p‘i²¹le̠⁵⁵|kuɯ³³nᴀ³³
nε²²mo²²|ᴀ³³vi̠⁵⁵|mɪ⁵⁵si²²|nε²²tɕ‘ɪ²²
ni̠³³mɒ¹³tɕ‘e¹³mo̠²¹|ni̠³³zo¹³|ni̠³³lᴀ̠³³|ni̠³³mɒ¹³
ʔa³⁵be⁴⁴|ʔɪ⁵⁵tɕɪ³³ʔɒ³³ts‘u²¹|ʔɪ⁵⁵nɒ⁵⁵ʔɒ³³ts‘u²¹|nɒ⁵⁵
mu⁴⁴ke⁵³|p‘o⁴⁴|p‘o⁴⁴ʑɑ³³|lu⁴⁴
ᴀ⁵⁵vi̠²¹ler²¹|ʂu̠²¹ʑu̠³³|mie⁵⁵çe³³|ner²¹tɕ‘e³³
ɑ⁵⁵ṇ⁵⁵|tɕi²¹fu̠³³|ʔmo̠²¹de²¹le²¹|ne⁵⁵za²¹
nε¹³so³³kuɯ²¹mo³³|tɕi²¹fu³³|mei⁵⁵fu²¹|nε³⁴zo²¹
nε³³mo³³|a⁵⁵ʑi̠²¹|me̠⁵⁵vuɯ³³|nε³³mɑ²¹
|ŋuᴀ²¹zɪ̠²¹||n̥ɑ⁵⁵zu²¹
n̥ɑ⁵⁵zu²¹ts‘u⁵⁵mu³³|e⁵⁵tse²¹ts‘ɑ⁵⁵pu²¹|n̥ɑ⁵⁵mu³³ts‘ɑ⁵⁵pu²¹|n̥ɑ⁵⁵zu²¹
ʑʌ³³çω³³|ɑ⁵⁵kɣ³³mɣ³³|ɑ⁵⁵kɣ⁵⁵mɣ³³|n̥ʌ⁵⁵zɑ³³
n̥ε³³mɑ⁵⁵|ts‘ɪ²¹ʔi⁵⁵p‘o³³|ts‘ɪ²¹ʔi⁵⁵p‘o³³|ʔi̠⁴⁴ʑi³³
n̥ε³³mɑ⁵⁵|vɪ⁵⁵mo²¹sa⁵⁵vu³³|n̥i³³ma⁵⁵sa⁵⁵vu³³|ɪ³⁵ʑi³³
|so²¹vu̠²¹|ᴀ⁵⁵nɑ³³|ᴀ⁵⁵nu³³
|su̠²¹vu̠²¹|mie⁵⁵çe³³|kɣ⁵⁵su²¹
|su̠²¹ʑu̠³³|mɣ⁵⁵fu³³|nε²¹tɕ‘ie³³
|su̠²¹vu̠³³|mie⁵⁵çe³³|nεr²¹ts‘ᴀ³³
|tɕi²¹fu³³|meŋ⁵⁵çi³³|nᴇ⁵⁵zo²¹'''}
rows[273]='ᴀ⁵⁵n̥e²¹zo³³；ᴀ⁵⁵n̥i²¹zo³³|vi̠⁵⁵mu³³n̥o²¹mɔ⁵⁵|ᴀ⁵⁵n̥e²¹zo³³\nn̥i²¹mᴀ⁵⁵|vi̠⁵⁵mo̠³³n̥e²¹mᴀ⁵⁵|n̥i²¹mᴀ⁵⁵\nᴀ⁵⁵k‘ᴀ³³|vi̠⁵⁵mu²¹n̥ɒ²¹k‘ᴀ³³|ᴀ⁵⁵k‘ᴀ³³\nko³³lo³³|vi̠²¹n̥ε²¹|ni⁵⁵ni⁵⁵\nko⁵⁵zu³³|ʔa²¹mæ³³ni²¹nɔ⁵⁵|ni²¹nɔ⁵⁵\nn̥e²¹bɑ³³或mo²¹tɪ³⁴bɑ⁵⁵|mo²¹k‘ɣ³³mo³³tɪ¹³|mo²¹k‘ɣ³³bɑ⁵⁵\nnie³³k‘a⁵¹|tʂ‘u̠³³fə³³n³³|nie³³mɒ³³\np‘ɒ²¹mu²¹|vɪ²¹nε̠²¹mu²¹nɣ⁵⁵|nɣ⁵⁵mɑ³³\nn̥ɪ²¹k‘ᴀ³³|mo̠²¹nei⁵⁵|nei⁵⁵nei⁵⁵\nkuɯ³³vu³³|ni²¹tɕ‘e̠³³nuɯ⁵⁵mo³³zo²¹|kuɯ³³ni³³\nᴀ⁵⁵zo²¹|ᴀ³³niᴀ⁵⁵zo²¹|ᴀ⁵⁵zo²¹\nni̠³³mo¹³|ni̠³³mɒ¹³nε³³ni̠³³|ni̠³³mo̠²¹\nnɒ⁵⁵|p‘ɒ⁴⁴mu²¹ne³⁵mɒ³³|nɒ⁵⁵\nlu⁴⁴|ta²¹tɕo⁴⁴vei²¹lu⁴⁴|lu⁴⁴\nner²¹tɕ‘e³³|ᴀ⁵⁵vi̠²¹ne²¹mo²¹|ner²¹mo²¹\np‘ɑ²¹m̠⁵⁵|p‘ɑ²¹m̠⁵⁵ʔny²¹mɑ²¹|ʔny²¹mɑ³³\nnε³³zo²¹|nε³³zo²¹nε¹³mo³³|nε³³mo³³\nɑ³³vu̠³³dɪ³³|ʑi̠²¹zo²¹nε³³zo²¹|nə⁵⁵mo³³\nn̥ɑ⁵⁵zu²¹||n̥ɑ⁵⁵mu³³\nn̥ɑ⁵⁵zu²¹|n̥ɑ⁵⁵zu²¹n̥ɑ⁵⁵mu³³|n̥ɑ⁵⁵mu³³\nn̥ɑ²¹zɑ³³|n̥i²¹sɑ³³ʂæ³³|n̥ʌ²¹mɑ³³\nma²¹tsɪ̠⁵⁵|ma²¹tsɪ̠⁵⁵ni²²mo²²|ni²¹mo²¹\nmạ²¹tsɪ⁵⁵|mạ²¹tsɪ⁵⁵nị²¹mo²¹|nị²¹mo²¹\nᴀ⁵⁵nu³³|ᴀ⁵⁵tɕe³³ᴀ⁵⁵nu³³|ᴀ⁵⁵nu³³\nkɣ⁵⁵ɣɯ⁵⁵|ʔe⁵⁵vi³³ʔe⁵⁵lε²¹|kɣ⁵⁵n̥i⁵⁵\nnε²¹tɕ‘ie³³|ʔe⁵⁵vi³³ʔe⁵⁵lε²¹|ni²¹n̥e⁵⁵mo²¹\nnεr²¹tsᴀ³³|ɪ⁵⁵vi²¹nεr²¹mo²¹|nεr²¹mo²¹\nnᴇ⁵⁵zɑ²¹|p‘ɑ²¹ṃ⁵⁵n̥ɣ²¹ɑŋ³³|nᴇ⁵⁵ɑŋ³³'
rows[274]='ᴀ⁵⁵n̥e²¹zo³³|zo³³ɣo³³或suɯ⁵⁵ɣɯ²¹|tɕ‘i⁵⁵mɔ⁵⁵|mɔ⁵⁵ʑo̠²¹\nn̥i²¹mᴀ⁵⁵|tɕ‘i⁵⁵sə²¹|tɕ‘i⁵⁵|mᴀ⁵⁵ʑo̠²¹\nᴀ⁵⁵kᴀ³³|sʏ⁵⁵ɣɯ²¹|tɕ‘i⁵⁵|mɒ⁵⁵ʑu̠²¹\nʔɑ³³k‘ɑ³³|so̠²¹ɣɯ³³|mu²¹ɬɑ̠²¹；mæ⁵⁵|mε⁵⁵ʑu³³\npə³³lə³³|so̠¹³ɣɯ²¹|ma²¹ɬa̠³⁴；mæ⁵⁵|bə³³mæ³³\nmo²¹kɣ³³bu⁵⁵或mo²¹tɪ³⁴|zu²¹ʑe²¹|tɕ‘i⁵⁵或mo²¹ɣo³³|me⁵⁵ʑe⁵⁵\nnie³³mɒ³³|ʂa⁵⁵vṳ⁵⁵|k‘u̠²¹me³³le̠⁵⁵|tʂ‘u̠³³muɪ⁵⁵\nnε̠²¹ke̠³³|fi³³|mε²¹|mε²¹fi³³\nnei⁵⁵nei⁵⁵|zɪ³³p‘u̠²¹|mɪ̠²¹ɬᴀ⁵⁵|n̥ɪ²¹tɕ‘ær⁴⁴\nkuɯ³³mo³³nᴀ³³zo²¹|ʂo³³tʂᴀ³³p‘o²¹|mᴀ²¹le̠⁵⁵|mᴀ²¹ʑu̠³³\nᴀ⁵⁵zo²¹|vu²²tɕε³³|me²¹dʑɯ²²|me²¹dʑɯ²²vu²²tɕε³³\nni̠³³mo̠²¹|zu⁵⁵tɕi̠³³|mi¹³dʑɒ̠²¹|nε⁵⁵ʑu⁵⁵\nnɒ⁵⁵|ɣo²¹tɕi³³|mi⁴⁴|mi⁴⁴nɪ³³zo²¹\nlu⁴⁴|ʑoŋ¹³|mi⁴⁴|mi⁴⁴ʑoŋ¹³\nner²¹mo²¹|p‘o²¹mᴀ³³|mer²¹|mer²¹ʑu̠²¹\nne⁵⁵mɑ⁵¹|ʔvṳ²¹dʑɑ⁵⁵|mɑ²¹ʔy⁵⁵|me²¹ʑo³³\nnε³³mo³³|ṃ¹³dzε̠³³|k‘ɯ²¹mo³³|ni²¹p‘o³³mo³³\nnε³³mo³³|dʑo̠³³k‘a̠³³|mε²¹zo²¹|mε²¹ʑo̠³³\nn̥ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹|ts‘ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹ts‘ɑ⁵⁵mu³³\nn̥ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹|ts‘ɑ⁵⁵mu³³|ts‘ɑ⁵⁵pu²¹ts‘ɑ⁵⁵mu³³\nn̥ʌ⁵⁵mω³³|ŋɑ²¹væ³³ts‘ɔ³³|ɑ⁵⁵ʑʌ³³mω³³|n̥i³³mɑ²¹\nn̥ε³³ma⁵⁵|bu⁴⁴dzɣ³³|mu²¹ni³³|bu⁴⁴dzɣ³³mɑ²¹ni³³\nn̥ε³³mɑ⁵⁵|bo³⁵dzɣ³³|çɪ²¹mo²¹|mi²¹ʑu̠³³\nᴀ⁵⁵nu³³|ɪu³³tsε⁵⁵p‘o²¹|mε²¹|mε²¹zu³³\nkɣ⁵⁵ʑi³³|ʔũ³³tsε⁵⁵|mε²¹|mε²¹ʑu̠²¹\nᴀ³³kᴀ²¹|xe²¹sε²¹p‘o³³|xe²¹sε⁵⁵mε²¹ne̠²¹|mε²¹zu³³\nnεr²¹mo²¹|ʔũ³³tsεr⁵⁵zo³³|mer²¹|mer²¹ʑu̠²¹\nnᴇ⁵⁵ɑŋ³³|ʔu²¹dʑᴇ⁵⁵|mɑ²¹n̥ɣ⁵⁵|ʔu²¹dʑᴇ⁵⁵mɑ²¹n̥ɣ⁵⁵'
rows[275]='zo³³|zo³³ɣo³³|zo³³tɕo⁵⁵\nzo³³|zo³³ɣo³³|zo³³tɕo⁵⁵\nzo³³|zo³³ɣɒ³³|zo³³tʂo⁵⁵\nzu³³|zu³³ɣε³³|zu³³ṇ⁵⁵lɣ³³\nzu³³|zu³³ɣə³³|zu³³tʂɔ̠¹³\nzu³³|zu³³ɣe³³|zu³³tɕu⁵⁵\nza̠²¹|za̠²¹ʔə̠²¹|ṇ²¹gɒ³³\nzɒ²¹|zɒ²¹ʑε²¹mɑ³³|zɒ²¹ɬɪ³³mɑ³³\nzɪ³³|zɪ³³ɣær³³|zɪ³³ɬɪ³³\nzo²¹|zo²¹ɣᴀ²¹|zo²¹li̠³³\nzo²¹|zo²¹ɣε²¹|zo²¹nuɯ³³ni²¹nuɯ⁵⁵p‘o²¹\nzo¹³|zo¹³ʑi¹³|zo¹³le¹³\nzɒ⁴⁴|zɒ⁴⁴ʑi⁴⁴ɒ⁴⁴|\nsɑŋ⁵³pɔ¹³ɔ⁴⁴|sɑŋ⁵³pɔ¹³ɔ⁴⁴du⁴⁴|ɔ⁴⁴\nʑo³³|ʑo³³ɣer³³|ʑo³³ɬi³³\nzɑ²¹|zɑ²¹ʑe²¹|zɑ²¹\nzo²¹|zo²¹ɣε⁵³|zo²¹lεi⁵⁵\nzo²¹|zo²¹kε̠³³vε²¹|a³³li̠³³p‘o²¹\nzu²¹|zu²¹uɑ²¹|gu⁵⁵dʑʅ²¹\nzu²¹|zu²¹ɣuɑ²¹|zu²¹lau²¹ə⁵⁵\nzɑ³³|zɑ³³ɣæ³³|zɑ³³li³³\nzɣ³³|zɣ³³zɪ³³|\nzɣ³³|zɣ³³ʑi³³|zɣ³³ka⁵⁵\nzo³³|zo³³ɣε³³|zo³³dʑᴀ̠²¹\nzo³³|zo³³ɣε³³|zo³³ɬi̠³³\nʑo³³|zo³³ɣε³³|ʑo³³ɬi̠³³\nzo³³|zo³³ɣεr³³|zo³³εr⁵⁵\nzɑ²¹|dʑʅ⁵⁵ɣu⁵⁵|dʑʅ⁵⁵li̠³³'
with P.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for p,s in rows.items():
  for r,line in enumerate(s.splitlines(),1):w.writerow([p,f'{r:02}',*(line.split('|')+['']*(4-len(line.split('|'))))])
