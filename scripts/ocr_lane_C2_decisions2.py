# -*- coding: utf-8 -*-
import json
from pathlib import Path
R=Path(__file__).absolute().parents[1];B='C145_148';p=R/f'data/ocr/{B}_visual_readings.tsv';p.write_text(p.read_text(encoding='utf-8-sig'),encoding='utf-8')
d=json.loads((R/'data/ocr/C137_140_review_decisions.json').read_text(encoding='utf-8'));d.update(scope='实际view_image查看PDF168–171四原始嵌图、四overlay和全部16张review；初读TSV落盘后再view_image全部16张独立二读核调值、附标、空白和边界。',layout={str(i):'verified' for i in range(168,172)},corrections=[],specific_issues=[],tone_needs_review=[[170,1,1],[170,22,2],[171,7,3]])
d['policies']['legacy_glyphs']+='EYʃ'
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def corr(p,r,c,new,reason):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
corr(168,16,4,'ma³³lu̠³³ɑ⁵⁵ɬɒ²¹dʑu̠²¹','二读末声母z有下逗点形，补记卷舌候选ʑ；精确字形编码仍待核。')
corr(169,28,2,'fE⁵⁵dy²¹','二读末行E形元音已保留。') if False else None
for p,r,c,msg in [(168,6,3,'ndo34原印'),(168,7,2,'单音节51原印'),(168,7,3,'首二调51 51原印'),(168,17,3,'首调34原印'),(169,6,3,'t‘u34原印')]:issue(p,r,c,'SOURCE_UNUSUAL_TONE',msg+'照录，不据系统改调。')
issue(170,1,1,'SOURCE_TONE_CONCATENATION','首上标可见2122连续四数字，可能排印或连调，照录整串待人工，不猜成21或22。')
issue(170,22,2,'SOURCE_UNMARKED_TONE','中间ni后无清楚独立调值，保留无调中项，不能补调。')
issue(171,7,3,'SOURCE_UNMARKED_TONE','原串nov ka55，首项可见v而无数字；照录并保持调值needs_review。')
issue(171,9,2,'SOURCE_THREE_DIGIT_TONE','原格213三位调照录。')
for p,r,c,msg in [(168,14,2,'末项(k‘i13)为原书括号'),(168,15,3,'整格括号读音为原书括号，不改成疑问标记'),(169,1,3,'同格分号两读完整保留')]:issue(p,r,c,'SOURCE_PUNCTUATION',msg+'。')
for p,r,c,msg in [(168,4,3,'m21后旧式ʃʅ样连字和分离撇号‘ɯ21；候选仅暂存，连字基字数量待符号册核定'),(168,3,3,'ndz后送气撇号照录，不据浊音期待删改'),(168,23,1,'m下小圈可见，暂记0325，不与下点混同'),(169,5,2,'nd后撇号及倒钩元音暂记nd‘ə'),(169,28,2,'f后旧式大写E形元音暂记E，不替为ε'),(170,16,1,'七音节长串核完整、未见越格，细小基字/附标编码仍待复核'),(170,1,4,'末声母旧式下逗点z暂记ndz，精确编码待核'),(171,15,3,'s后Y形元音暂记Y，不据音系改为y'),(171,24,3,'n下齿形附标和A下横分别暂记，编码待核')]:issue(p,r,c,'GLYPH_ENCODING_UNRESOLVED',msg+'。')
(R/f'data/ocr/{B}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
