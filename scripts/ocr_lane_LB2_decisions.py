# -*- coding: utf-8 -*-
import csv,json,re
from pathlib import Path
from datetime import datetime,timezone,timedelta
root=Path(__file__).absolute().parents[1]
b='D402_405'
rows=list(csv.DictReader((root/f'data/ocr/{b}_visual_readings.tsv').open(encoding='utf8'),delimiter='\t'))
cor=[]
for r in rows:
 for c in range(1,5):
  v=r[f'c{c}']; new=re.sub('u(̠?)ɪ',r'u\1ɯ',v)
  if new!=v:cor.append(dict(page=int(r['pdf_page']),row=int(r['dialect_id']),column=c,new=new,reason='二读u后为连写ɯ形，初稿误为ɪ；保留原稿与旧式字形疑点。'))
def fix(p,r,c,v,reason):cor.append(dict(page=p,row=r,column=c,new=v,reason=reason))
fix(425,1,2,'n̩i̠⁵⁵；ɣu̠ɯ⁵⁵','二读第二读元音为uɯ连写，补末字形。')
issues=[dict(page=p,row=r,column=c,code=code,message=m) for p,r,c,code,m in [
 (426,24,1,'UNRESOLVED_SOURCE_GLYPH','送气后宽工字形清楚但Unicode未定，暂[?]，保留切片人工核对。'),
 (428,9,3,'SOURCE_TONE_CHECK','原印上标333照录；与邻格33不同，不作自动修正。'),
 (428,16,4,'SOURCE_TONE_CHECK','第二音节原见单调值3，照录，留排印疑点。'),
 (428,28,3,'SOURCE_TONE_CHECK','原格ʔn下点后未辨调值，不从邻格补21。'),
 (427,9,3,'SOURCE_GLYPH_CHECK','ᴀ上鼻化及下横可见，精确编码与附着待核。'),
 (427,26,3,'SOURCE_GLYPH_CHECK','ᴀ上鼻化可见，准确字形待符号册。'),
 (427,28,2,'SOURCE_GLYPH_CHECK','声门后小型大写E及上波纹，精确Unicode候选待核。')]]
d=dict(reviewer='agent:Codex-LB2',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='Actual all four source pages and overlays, all 16 seven-row sheets initial read; TSV saved, then all 16 sheets actually viewed again for each cell tone, marks and blanks.',policies=dict(legacy_glyphs='ᴀɪɒɛʅɿʑʂɣʉɬʐɴɷṣẓω',legacy_glyph_message='旧式IPA字形暂编码，精确Unicode对应仍待符号册或人工裁决，不按音系补字。',combining_message='细下横、下点、鼻化、成音节附标已对图，精确编码及附着仍需复核。'),corrections=cor,specific_issues=issues,tone_needs_review=[[428,9,3],[428,16,4],[428,28,3]])
(root/f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
