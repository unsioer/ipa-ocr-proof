# coding: utf-8
import json,datetime,pathlib
p=pathlib.Path('data/ocr');b='D418_421';d=json.loads((p/'D410_413_review_decisions.json').read_text(encoding='utf-8'));d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[dict(page=443,row=5,column=1,new='ti⁵⁵',reason='二读i与t同处基线，初读上标j编码不当；t下弯字形另留疑。')],specific_issues=[],tone_needs_review=[])
for page,row,col,msg in [(442,9,1,'元音上弧/波纹暂记鼻化候选，实际曲线与Unicode待核。'),(443,5,1,'t下弯钩形原样可见，ti候选未表示该钩，待符号册裁决。'),(443,19,1,'o上鼻化波纹、下短横均可见，附着/编码待核。'),(444,16,3,'f下小点/短横与u下两点均可见，暂编码下横及双点，需人工核对。'),(444,26,1,'声母下伸z形与舌尖元音相邻，暂记ʑɭ，具体字形待核。'),(444,28,4,'原图元音为大写epsilon样旧式形，暂ɛ候选，精确Unicode待核。')]:d['specific_issues'].append(dict(page=page,row=row,column=col,code='SOURCE_MARK_ENCODING',message=msg))
(p/f'{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
f=p/f'{b}_visual_readings.tsv';f.write_text(f.read_text(encoding='utf-8-sig'),encoding='utf-8')
