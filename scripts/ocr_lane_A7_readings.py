# coding: utf-8
from pathlib import Path
import csv
p=Path('data/ocr/C257_260_visual_readings.tsv')
blocks={280:'''zo³³ nd‘u³³|ᴀ²¹mo̱³³nd‘u³³|ɬi²¹ bɣ²¹|ɬi²¹ bɣ²¹
zo³³ du³³|ʔᴀ²¹mo̱³³du³³|ɬɣ²¹ bɣ²¹zo³³|ɬɣ²¹ bɣ²¹mo̱²¹
zo³³ nd‘u³³|ᴀ²¹mɒ³³nd‘u³³|ɬi²¹ bɛ²¹|ɬi²¹ bɛ²¹
zu³³ nd‘ɯ³³|ʔɑ²¹mɛ³³nd‘ɯ³³|ɬi⁵⁵zu³³|ɬi⁵⁵lɑ³³mɛ²¹
zu³³ nd‘ɯ⁵⁵|mə³³nb‘ɯ⁵⁵|ɬi⁵⁵zu³³|ɬi⁵⁵mə³³
zu³³ ndu³³|ɑ²¹mɛ³³ndu³³|ɬi²¹bɑ⁵⁵|ɑ²¹mɛ³³ɬi³³
zɑ̱²¹ du̪³³|zʅ²¹mɛ̱²¹du̪³³|zɑ̱²¹ zʅ²|zʅ²¹ mɒ³³
zɒ²¹ tu̱²¹|ɛ²¹mɛ²¹tu̱²¹|ɬɣ̪⁵⁵|ɬɣ⁵⁵ɛ²¹mɛ²¹
zɪ³³ duɯ⁴⁴|mæɾ³³ duɯ⁴⁴|ɬɪ⁵⁵ zɪ³³|ɬɪ⁵⁵ mæɾ³³
zo²¹ to²²|ᴀ²¹mɛ²¹to²²|li⁵⁵ zo²¹|li⁵⁵ᴀ²¹mɛ²¹
zo²¹do²²|mɛ²¹do²²|li²¹ zo²¹|li²¹ mɛ²¹
ndɣ̱³³ zo¹³|ndɣ̱³³ nu⁵⁵|lɛ̱³³|lɛ̱³³nu⁵⁵
zɒ⁴⁴ du²¹ɒ⁴⁴|zɒ⁴⁴mi⁴⁴du²¹ɒ⁴⁴|lɪ⁵⁵ ɒ⁴⁴|lɪ⁵⁵ ɒ⁴⁴
||lie²¹|lie²¹
zo̱³³du²¹|mɛɾ³³ du²¹|ɬi³³ zo̱³³|ɬi³³ mɛɾ³³
zɑ²¹ du̪⁵⁵|ze²¹mɛ²¹du̪⁵⁵|ʔl²¹ pɑ²¹|ʔl²¹mɑ³³
zo²¹du³³|zo²¹mɛ³³du³³|zɪ²¹po⁵⁵|li²¹ mo³³
zo²¹ du̪³³|nɪ̱³³ du³³|li⁵⁵ po⁵⁵|li⁵⁵mɑ³³
zu²¹du⁵⁵|zu²¹ mɑ²¹du⁵⁵|li²¹ zu²¹|li²¹mu³³
zu²¹ du⁵⁵pu²¹|zu²¹ du̱⁵⁵mɑ²¹|li²¹ zu²¹|li²¹ mu³³
do²¹ zɑ³³|do²¹ mɑ³³|lɷ⁵⁵ pɑ⁵³|lɷ⁵⁵ mɑ³³
zɣ³³ d‘u³³|a²¹ mu³³ d‘u²²|lɪ³³|lɪ³³
zɣ³³ du³³|a²¹ mu³³du³³|lɪ³³ zɪ̱³³|lɪ³³ mɑ⁵⁵
zo³³du³³|ne⁵⁵du³³|ne⁵⁵du³³|ɬi³³zo³³
zo³³du²¹|ᴀ²¹mɛ²¹du²¹|ɬi³³zo³³|ɬi³³nie⁵⁵
zo̱³³du²¹|ᴀ²¹mɛ³³du²¹|ɬi³³zo̱³³|ɬi³³mu²¹
ᴀ⁵⁵du²¹|ᴀ²¹mɛɾ³³du²¹|ɬi³³zo³³|ɬi³³mɛɾ³³
du̪⁵⁵zɑ²¹|du̪⁵⁵ɑŋ³³|ḷ²¹pɑ²¹|ḷ²¹ɑŋ³³'''}
with p.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4'])
 for n,block in blocks.items():
  for r,line in enumerate(block.splitlines(),1):w.writerow([n,r]+line.split('|'))
block='''ɬᴀ̱³³ bɣ³³|ɦə²¹|k‘ɯ²¹ tɔ³³
ɬɣ³³ bɣ³³|ɦə²¹|
ɬᴀ̱²¹ bɛ²¹|ɦ‘ə²¹|
ɬɑ̱²¹ zu³³|ɦ‘ɛ²¹|k‘ɯ̱²¹ lɯ̱²¹
ɬɑ³³ zu³³|ɦɣ²¹|ʔa⁵⁵ kiɛ̱¹³
|ɦi²¹|bo⁵⁵
le⁵⁵ bɛ⁵¹|xi³³|xi³³k‘u̪¹³
ɬɛ⁵⁵|hɛ²¹|hɛ²¹ dɪ³³
ɬᴀ³³ zɪ³³|hɛ̰̃²¹³|zɪ̱⁵⁵ do̱²¹ lɯ³³
lɛ̱³³ zo²¹|xɛ²²|xɛ²² ku̱ɯ⁵⁵ lᴀ³³
ɬi⁵⁵ zo²¹|xɛ²²|xɛ²² dzɪ̱²²
lɒ⁵⁵|n̥ᴀ̱³³|fᴀ̱²¹tɕẽ³³
la²¹ ɒ⁴⁴|zɪ³³|ʔu̱³³ di²¹
diu²¹ diu²¹|pɑ⁴⁴ tʂu¹³|t‘oŋ⁴⁴
ɬie³³ zo̱³³|xie²¹|xie²¹ di³³
lɪ̱³³ pɑ²¹|hi⁵⁵ ʔlu̪³³|hi⁵⁵ k‘u̪³³
lei⁵⁵ po³³|hei²¹|kɛ³³
li⁵⁵ zo²¹|ɑ³³ k‘ɯ³³|ɑ³³ k‘ɯ³³
lᴀ³³ zu²¹|hi⁵⁵|
sɛŋ³³ sɛŋ³³|hi⁵⁵|zʅ²¹tɯ⁵⁵
|hi³³|ni³³ kɑ³³
ɬɛ³³|ʂʅ³³ kua³³|
ɬɛ³³|hɪ³³|nɪ³³ ko³³
ɬi³³zo³³|xɛ̱²¹|xɛ²¹kɛ⁵⁵
ɬiɛ̱³³zo³³|xie²¹|ᴀ⁵⁵tᴀ³³
ɬe³³zo̱³³|xie²¹|xie²¹
ɬi³³zo³³|xie²¹|ᴀ⁵⁵tᴀ³³
|hi⁵⁵|'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([281,r]+line.split('|')+[''])
block='''ko̱⁵⁵mo̱²¹；go̱⁵⁵mo̱³³p‘ɑ̱³³|ɦə²¹ mo̱²¹|ʂʅ³³ ɦə³³|ŋɔ³³ ɦə³³
ʔᴀ²¹ku⁵⁵mo̱²¹|ɦə²¹ mo̱²¹|ʂʅ³³ ɦə³³|ŋə³³ ɦə³³
|ɦə²¹ mo̱²¹|çi³³ ɦə²¹|ŋɒ²¹ ɦə³³
|h‘ɛ²¹ mu²¹|çi³³ ɦɛ⁵⁵|tso³³ɦɛ³³
ʔa⁵⁵to⁵⁵|ɦə²¹ mu²¹|çi³³ ɦə⁵⁵|ts‘ɔ²¹ ɦə²¹
tɕ‘o⁵⁵n̥o⁵⁵|hi²¹ mo²¹|ʂʅ³³ hi²¹|ŋgu³³ hi²¹
zɪ̱³³ t‘e⁵⁵|xi̱³³ ku̱³³li̱³³|ʂʅ²¹ xi³³|ŋɯ³³xi³³
hɛ²¹ gɣ³³|hɛ²¹ ki⁵⁵|tʂi⁵⁵ hɛ²¹|ŋɒ³³lɒ²¹hɛ̱²¹
ᴀ⁴⁴to⁴⁴ko⁴⁴|hɛ̰̃²¹³m̩²¹|po⁵⁵ hɛ̰̃²¹³|tso⁴⁴hɛ̰̃²²
ko³³ mᴀ³³|xɛ²² mo³³|çi⁵⁵ xɛ⁴⁴|tsu⁵⁵ xɛ²²
t‘ᴀ̱²¹ lo²² k‘o²¹|xɛ²² mo²²|ʂi⁵⁵ xɛ²²|vu⁵⁵ xɛ²²
t‘ɒ̱²¹ ɣo̱²¹|n̥ᴀ̱³³ mo̱²¹|çɛ̱³³ n̥ᴀ̱³³|tsᴀ̱²¹ n̥ᴀ̱⁵⁵
t‘a²¹ ɣa⁴⁴mɒ³³|zɪ³³ de²¹ mɒ³³|xɪ⁵⁵ zɪ³³|tçi⁵⁵ ko⁵⁵ zɪ³³
t‘ɑn²¹ɣo²¹|pɑ⁴⁴ niɔ¹³|ʑe²¹ pɑ⁴⁴|bia⁵³ pɑ⁴⁴
xie²¹kᴀ⁵⁵ mo²¹di³³||ʂʅ³³ xie²¹|tʂᴀ³³xie²¹
|hi⁵⁵ mɑ³³|ʂʅ²¹hi⁵⁵|ve²¹ hi⁵⁵
||ʂʅ²¹hei⁵⁵|ŋe³³hei⁵⁵
ka⁵⁵ t‘e²¹|xɪ³³ mo³³|çi⁵⁵ xɪ³³|ŋɛ³³xɪ³³
t‘ɑu²¹vu⁵⁵n̥i³³|hi⁵⁵ mu³³|hi⁵⁵ ʂʅ²¹ hi⁵⁵|ŋuɑ²¹ ni⁵⁵
t‘ɑ²¹ui⁵⁵n̥i³³||ʂʅ²¹ bɛ²¹ hi⁵⁵|mɑ²¹ hi⁵⁵
t‘ɑ⁵⁵ ɣɷ⁵⁵|dɑ²¹ hi³³ mɑ³³|çi⁵⁵ hi³³|ŋuɑ⁵³ hi⁵⁵
ʂʅ²¹ mo²¹ go⁵⁵|ʂʅ²¹ mo²¹|zʅ³³ ʂʅ³³|gɒ³³ lɒ³³ ʂʅ³³
dʑɛ³³ gu²¹|ʂʅ²¹ mo²¹|zʅ³³ hɪ³³|gɔ³⁵ lu̱³³ zɪ̱³³
p‘e³³lo³³kᴀ⁵⁵|xɛ̱²¹mo²¹|ʂʅ³³xɛ̱²¹|tsɑ̱³³xɛ̱²¹
die³³kᴀ⁵⁵mo²¹|xie²¹mo²¹|çi³³xie²¹|tsᴀ³³xie²¹
die³³kᴀ⁵⁵|xɛ²¹sɛ²²|ʂʅ³³xie²¹|tsᴀ³³xie²¹
xie²¹kᴀ⁵⁵|xie²¹mo²¹|sɪ³³xie²¹|mo̱²¹xie²¹
t‘ɑŋ²¹ɣo³³|hi⁵⁵ɑŋ³³|ʂʅ²¹hi⁵⁵|vɛ²¹hi⁵⁵'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([282,r]+line.split('|'))
block='''n̥ɛ̱⁵⁵dzɔ²¹ɦə²¹|ɦᴀ̱⁵⁵tʂ‘e̱²¹|kɣ²¹bɣ²¹hə²¹
t‘u²¹tʂᴀ²¹hə²¹|ɦᴀ̱⁵⁵tʂ‘ɣ²¹|kɣ²¹bɣ²¹hə²¹
|ɦᴀ̱⁵⁵tɕ‘e̱²¹|ko²¹ bɛ²¹
t‘u²¹k‘u⁵⁵ɦ‘ɛ²¹|dzu²¹hɑ̱²¹hɛ²¹bɣ²¹|tçi⁵⁵mo²¹ɦɛ²¹
|ɦa̱¹³ts‘ɔ²¹|mə⁵⁵ mo²¹ ɦə²¹
zɪ̃¹³ tsɪ³³|dzo²¹ hɑ¹³tʂ‘e³³tɕ‘e⁴⁴|go³³bu⁵⁵hĩ⁵⁵
|ʔɯ⁵¹ p‘ɯ³³|dzɒ³³ m̩³³xi̱³³
mu⁵⁵pɒ²¹hɛ̱²¹|hɛ²¹bo³³zɒ²¹|hɛ²¹ zɒ²¹
n̥ɪ⁵⁵ hɛ̰̃²¹³|ʂo⁴⁴ hɛ̃⁴⁴|tɕ‘ɪ²¹ ʂə⁴⁴hɛ̃⁴⁴
ni⁵⁵ bo²¹ xɛ²²|ko⁵⁵ xɛ²²|tso²²mo²²xɛ²²
nɨ⁵⁵ xɛ²²|kɯ³³ xɛ²²|dzo²²ko⁵⁵xɛ²²
|n̥ᴀ̱³³lɒ¹³|tsᴀ¹³fᴀ̱²¹n̥ᴀ̱⁵⁵
ʔɒ⁵⁵ni⁵⁵tɕ‘i⁴⁴zɪ³³|zɪ³³ ko⁵⁵|ʔɒ⁵⁵ lu⁵⁵mɒ³³zɪ³³
mie¹³ vɑŋ⁴⁴pɑ⁴⁴||mu⁴⁴mu¹³pɑ⁴⁴
n̥e²¹tɕ²¹xie²¹|ʂo⁵⁵ xie⁵⁵|dzo̱²¹dʑe²¹xie²¹
|dzɑ̱⁵⁵ ce³³|
|hei³³ ky²¹|
ni⁵⁵ xɑ²¹xɪ³³|xɪ³³ kə̱³³ bɛ³³|dzo³³gu³³gɛ³³
nie²¹ hi⁵⁵|hi⁵⁵ ku⁵⁵|lu⁵⁵ tsu²¹hi⁵⁵
nie²¹ hi⁵⁵|mi⁵⁵na³³ hi⁵⁵|dzu⁵⁵pe⁵⁵zu²¹tɯ⁵⁵
xɷ³³ hi³³|xɑ³³ dɣ²¹|dzɑ²¹pi⁵⁵hi³³
t‘u³³ tʂɑ³³|p‘o²¹ dz‘ɪ³³|tʂ‘o⁴⁴mu³³dɣ³³
tsɑ³³ hɪ³³|p‘o²¹ dzɪ³³|dzɑ³³mu³³hɪ³³
n̥e̱²¹xɛ̱²¹|xo⁵⁵zɪ̱⁵⁵|dzo²¹sɛ⁵⁵xɛ̱²¹
nie̱²¹tᴀ²¹xie²¹|so⁵⁵xie²¹|ko⁵⁵tɣ²¹xie²¹
nɛ̱²¹tɕ²¹xie²¹|so⁵⁵xie⁵⁵|ko⁵⁵tɣ²¹xie²¹
nie̱²¹tɛ̱ɾ²¹xie²¹|so⁵⁵xie⁵⁵|ᴀ⁵⁵tɕɛ̱²¹xie²¹
ʔṇ⁵⁵ts‘ɪ²¹hi⁵⁵|tsɪ⁵⁵ko³³|'''
with p.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 for r,line in enumerate(block.splitlines(),1):w.writerow([283,r]+line.split('|')+[''])
