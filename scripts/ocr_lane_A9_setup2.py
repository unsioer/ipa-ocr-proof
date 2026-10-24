# -*- coding: utf-8 -*-
import json
from pathlib import Path
m=[dict(pdf_page=344,printed_page=321,words=['扎头线','绳子','棕绳','麻绳'],has_dialect_labels=False),dict(pdf_page=345,printed_page=322,words=['皮绳','麻袋','皮口袋'],has_dialect_labels=True),dict(pdf_page=346,printed_page=323,words=['疙瘩','活疙瘩','死疙瘩','枪'],has_dialect_labels=False),dict(pdf_page=347,printed_page=324,words=['弓','弩','箭'],has_dialect_labels=True)]
Path('data/ocr/C321_324_headwords.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
