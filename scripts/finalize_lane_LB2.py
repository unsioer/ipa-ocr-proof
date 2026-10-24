# -*- coding: utf-8 -*-
"""LB2 assembler: inspect decomposable marks only in a derived status view."""
from pathlib import Path
source = (Path(__file__).absolute().parent / 'finalize_lane_A.py').read_text(encoding='utf8')
source = source.replace("marks = [c for c in value if unicodedata.combining(c)]", "marks = [c for ch in value if ch != 'ç' for c in unicodedata.normalize('NFD', ch) if unicodedata.combining(c)]")
exec(compile(source, __file__, 'exec'))
