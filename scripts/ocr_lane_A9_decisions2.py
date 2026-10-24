# -*- coding: utf-8 -*-
import json,datetime
from pathlib import Path
b='C321_324';d=json.loads(Path('data/ocr/C313_316_review_decisions.json').read_text(encoding='utf-8'));d['review_date']=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat();d['corrections']=[];d['specific_issues']=[]
for p,r,c,v,msg in [(344,1,2,'tʂᴀ̱²¹','二读小型大写元音下横补记。'),(344,2,2,'tʂᴀ̱²¹','二读元音下横可见。'),(344,3,2,'tʂᴀ̱²¹','二读元音下横可见。'),(344,21,3,'dʑi̱²¹ bɤ²¹ hɪ⁵³','二读i下短横补记。'),(345,9,1,'nɪ³³ tʂᴀ̱³³','二读元音下横补记。'),(345,12,3,'ndʐe̱³³ p‘o⁵⁵ ni³³','二读首元音下横补记。'),(346,14,3,'i̱⁴⁴ ku⁴⁴ ki⁵³','二读首元音下横可见。'),(347,10,3,'no²¹ bᴀ̱³³ to²²','二读元音下短横补记。')]:d['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=msg))
for p,r,c,code,msg in [(344,26,1,'UPPER_V_MARK','原印u上小v形符暂记组合caron；符号功能与编码待核。'),(344,27,1,'UPPER_V_MARK','原印u上小v形符暂记组合caron；不可据语言学删除。'),(344,27,4,'SOURCE_SINGLE_TONE_DIGIT','原印首调仅可见上标3，照录不补第二位。'),(345,16,3,'SOURCE_GLOTTAL_ONLY','末尾原印喉塞样字后仅21，无元音，照录。'),(345,25,2,'SOURCE_OR_VARIANTS','原书两变体用汉字或连接，原样保存。'),(346,11,2,'LONG_READING_CHECK','原书长串多音节按格保留，末音节si候选待核。'),(346,11,3,'LONG_READING_CHECK','原书长串及下附标保留，留人工核验。'),(346,21,3,'FAINT_PRINT','首音节极淡，暂读tɑ²¹；需要原图人工复核。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
