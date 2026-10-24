# -*- coding: utf-8 -*-
from pathlib import Path
source=(Path(__file__).parent/'finalize_lane_A.py').read_text(encoding='utf8')
source=source.replace("marks = [c for c in value if unicodedata.combining(c)]", "marks = [c for ch in value if ch != 'ç' for c in unicodedata.normalize('NFD', ch) if unicodedata.combining(c)]")
source=source.replace("if marks or '[?]' in value else 'not_applicable'", "if marks or '[?]' in value or 'ʅ' in value else 'not_applicable'")
exec(compile(source,__file__,'exec'))
