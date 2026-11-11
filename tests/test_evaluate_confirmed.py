import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from evaluate_confirmed import compare,nfd_cer

class EvaluationTests(unittest.TestCase):
    def test_nfd_cer_is_unweighted_and_canonically_equivalent(self):
        self.assertEqual(nfd_cer('ã³³','ã³³')['cer'],0)
        result=nfd_cer('a̠³³','ba³³')
        self.assertEqual(result['reference_chars'],4)
        self.assertEqual(result['errors'],2)
        self.assertEqual(result['cer'],0.5)
        self.assertEqual(nfd_cer(' a³³\u200b','a³³')['cer'],0)
        self.assertIsNone(nfd_cer('','x')['cer'])

    def test_superscript_modifiers_are_diacritics_not_base_letters(self):
        denominator,errors=compare('kʷa³³','ka³³')
        self.assertEqual(denominator['letter'],2)
        self.assertEqual(denominator['diacritic'],1)
        self.assertEqual(errors[0]['category'],'diacritic')

    def test_chinese_annotations_are_not_ipa_letters(self):
        denominator,errors=compare('或a³³','或a³³')
        self.assertEqual(denominator['letter'],1)
        self.assertEqual(denominator['other'],1)
        self.assertEqual(errors,[])
    def test_attached_mark_movement_is_two_errors(self):
        denom,errors=compare('a̠b','ab̠')
        self.assertEqual(denom['diacritic'],1)
        self.assertEqual([e['operation'] for e in errors],['deletion','insertion'])
        self.assertTrue(all(e['category']=='diacritic' for e in errors))

    def test_canonical_equivalence_and_exact_mark_encoding(self):
        self.assertEqual(compare('ã³³','ã³³')[1],[])
        self.assertEqual(compare('a̠³³','a̱³³')[1][0]['category'],'diacritic')

    def test_letters_aspiration_and_tones_are_separate(self):
        _,errors=compare('p‘a̠⁵³','ba³³')
        self.assertEqual(sorted(e['category'] for e in errors),['diacritic','diacritic','letter','tone'])

    def test_missing_syllable_counts_base_and_digits(self):
        _,errors=compare('ta³³ni²¹','ta³³')
        self.assertEqual(sum(e['category']=='letter' for e in errors),2)
        self.assertEqual(sum(e['category']=='tone' for e in errors),2)
