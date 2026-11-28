# -*- coding: utf-8 -*-
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from build_pattern_review_queue import syllables

class PatternSyllables(unittest.TestCase):
    def test_full_latin_extended_and_ipa_onsets(self):
        self.assertEqual([s['body'] for s in syllables('ŋi³³ȵi²¹mʏ⁵⁵')],['ŋi','ȵi','mʏ'])

    def test_stacked_marks_and_greek_symbols_are_not_split(self):
        self.assertEqual([s['body'] for s in syllables('ɣɯ̠̪³³tɕ‘ε²¹')],['ɣɯ̠̪','tɕ‘ε'])

    def test_chinese_annotations_and_multiple_readings(self):
        self.assertEqual([s['text'] for s in syllables('说明：mə³³（或mə˞²¹）')],['mə³³','mə˞²¹'])

    def test_source_spans(self):
        raw='ŋi³³，ɣu²¹'
        for s in syllables(raw):self.assertEqual(raw[s['span'][0]:s['span'][1]],s['text'])
