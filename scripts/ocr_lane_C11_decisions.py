# coding: utf-8
import json,pathlib,datetime
b='C341_344'
d=dict(reviewer='agent:Codex-C11',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='Actual four originals and overlays checked; all 16 seven-row sheets initial read; TSV saved before actual second viewing of all 16 sheets, including tones, fine under-marks, long readings and source blanks.',policies=dict(legacy_glyphs='ᴀɪɒɛʅɿʑʂɣʉɬʐᴇɴ',legacy_glyph_message='旧式字形按可见形暂编码，Unicode对应待符号册或人工裁决。',combining_message='已对图检查细附标，类别、附着和Unicode暂定，需符号册或人工核验。'),corrections=[],specific_issues=[dict(page=364,row=1,column=2,code='SOURCE_SINGLE_TONE',message='末音节原印仅单个上标2，照录，不补成双数字；待人工复核排印。')],tone_needs_review=[[364,1,2]])
pathlib.Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
