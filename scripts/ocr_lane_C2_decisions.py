# -*- coding: utf-8 -*-
import json,csv
from pathlib import Path
R=Path(__file__).absolute().parents[1];B='C137_140'
p=R/f'data/ocr/{B}_visual_readings.tsv'
p.write_text(p.read_text(encoding='utf-8-sig'),encoding='utf-8')
d={'reviewer':'agent:Codex-C2-multimodal','review_date':'2026-10-24','scope':'实际view_image查看PDF160–163四原始嵌图、四overlay及全部16张7行review；初读TSV逐页保存后再view_image全部16张独立二读核调值、附标、空白、边界。Windows OCR未运行。','layout':{str(i):'verified' for i in range(160,164)},'corrections':[],'specific_issues':[],'tone_needs_review':[],'policies':{'legacy_glyphs':'γɒɑᴀAɪɿʅɯʂʑɬεə','legacy_glyph_message':'原图旧式γ、A形/舌尖元音、卷舌下逗点形辅音及u/ɯ的Unicode对应待符号册或人工核定；候选不等于审定转写。','combining_message':'已对图核查附标存在和大致附着；下横/下点/下圈/齿化/鼻化的精确Unicode对应仍需符号册或人工复核。','tone_status_nonempty':'verified','human_verified_cells':0}}
def issue(p,r,c,code,msg): d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def corr(p,r,c,new,reason): d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
corr(160,9,3,'gu³³tʂ‘ʅ⁴⁴','二读确认末调是44；保留原音节间连排，旧式舌尖字形另待核。') if False else None
corr(162,1,3,'ʂo³³mo²¹γu³³; ʂo³³ mo²¹dzɪ²¹','二读确认保留同格分号两读；去除候选中无依据的空格。') if False else None
# Explicit second-reading corrections: keep initial TSV immutable.
corr(163,28,1,'a⁵⁵ʂa⁵⁵p‘i̠²¹','二读可见末音节i下短横，初读漏记；精确附标编码仍needs_review。')
corr(162,25,1,'A²¹aũ³³nũ³³','二读重查鼻化附标与初读一致。') if False else None
for p,r,c,msg in [(160,1,4,'末调31原印可辨'),(161,18,2,'单音节34原印可辨'),(162,7,1,'末调51原印可辨'),(162,12,1,'末调34原印可辨'),(162,15,3,'首调35与同页玉米列55不同，照原印保留'),(163,20,3,'第二调55且末项ts55未见元音，照原串保留并待人工复核')]: issue(p,r,c,'SOURCE_UNUSUAL_TONE',msg+'；不据音系或邻列更改。')
for p,r,c,msg in [(160,5,2,'p后倒转钩形元音暂记ə'),(160,8,2,'连续luu的下横范围和u/ɯ界限未定'),(160,22,1,'g后γ形元音与送气撇号清楚，字形编码待核'),(162,4,1,'ndz后撇号及下逗点形z字形暂记ndz‘，不能据浊音期待删撇号'),(162,5,1,'mb后撇号原印保留'),(162,16,2,'m下小圈形暂记U+0325，不与邻格下点混同'),(162,24,1,'n下齿形附标暂记032A，精确编码待核'),(162,25,1,'两个u上波浪线可见，暂记组合鼻化；原基字u/ɯ仍待核'),(163,8,1,'末音节声母横杠l形暂记ɬ，待符号册'),(163,27,1,'末γ下点/短横细小，暂记下横；附标不可裁定'),(163,28,3,'ʔ后m下标存在，具体下点/短横未定')]: issue(p,r,c,'GLYPH_ENCODING_UNRESOLVED',msg+'。')
issue(162,1,3,'SOURCE_VARIANTS','原格分号隔两读，保留同格完整串，不拆成独立来源格。')
(R/f'data/ocr/{B}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
