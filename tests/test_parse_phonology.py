import contextlib
import copy
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
import parse_phonology as p


class ParserTests(unittest.TestCase):
    def setUp(self):
        self.rules=dict(onset_last_header='lɡ',tone_digits='12345',tone_lengths=[2,3],
                        tone_inventory_by_dialect={},syllabic_nuclei=['m̩','ŋ̩'])
        self.inv={'01':dict(onsets={'m','p','p‘','t','ts‘','ʔ','h'},rhymes={'u','i','ɑ','a','ã','u̪','sa'}),
                  '02':dict(onsets={'k','s'},rhymes={'e'})}

    def parse(self,text):return p.parse_cell(text,'01',self.inv,self.rules)
    def codes(self,result):return {w['code'] for w in result['warnings']}

    def test_multisyllable_and_aspiration(self):
        r=self.parse('mu³³ts‘ɑ⁵⁵')
        self.assertEqual(r['status'],'parsed_reference_only')
        self.assertEqual([s['selected'] for s in r['syllables']],[{'onset':'m','rhyme':'u'},{'onset':'ts‘','rhyme':'ɑ'}])

    def test_independent_h_is_not_aspiration(self):
        self.assertNotIn('LEGACY_ASPIRATION_H',self.codes(self.parse('hu²¹')))
        self.assertIn('LEGACY_ASPIRATION_H',self.codes(self.parse('phu²¹')))

    def test_combining_marks_stay_with_base(self):
        raw='pã²¹³';r=self.parse(raw)
        self.assertEqual(r['raw'],raw)
        self.assertEqual(r['syllables'][0]['graphemes'],['p','ã'])
        self.assertEqual(r['syllables'][0]['tone_digits'],'213')
        self.assertEqual(r['status'],'parsed_reference_only')

    def test_diacritic_not_silently_removed(self):
        r=self.parse('mu̠³³')
        self.assertIn('DIACRITIC_REFERENCE_MISMATCH',self.codes(r))
        self.assertEqual(r['syllables'][0]['body_raw'],'mu̠')
        self.assertIsNone(r['syllables'][0]['selected'])

    def test_syllabic_nasal_is_unverified_extension(self):
        r=self.parse('ʔm̩²¹')
        self.assertIn('REFERENCE_EXTENSION',self.codes(r))
        self.assertEqual(r['syllables'][0]['selected'],{'onset':'ʔ','rhyme':'m̩'})

    def test_ascii_tone_and_missing_digit(self):
        r=self.parse('ne3')
        self.assertTrue({'ASCII_TONE_DIGITS','TONE_LENGTH'}<=self.codes(r))
        self.assertEqual(r['raw'],'ne3')

    def test_unbalanced_group_and_orphan_mark(self):
        self.assertIn('UNBALANCED_BRACKET',self.codes(self.parse('(mu³³')))
        self.assertIn('ORPHAN_DIACRITIC',self.codes(self.parse('̠mu³³')))

    def test_alternatives_parenthetical_reading_and_annotation(self):
        r=self.parse('mu³³或pu²¹；hu⁵⁵(pu²¹)(被动态)')
        self.assertEqual(len(r['syllables']),4)
        self.assertEqual([s['branch_index'] for s in r['syllables']],[0,1,2,2])
        self.assertEqual(r['syllables'][-1]['group_depth'],1)
        self.assertEqual(r['annotations'][0]['text'],'被动态')
        self.assertNotIn('MISSING_TONE',self.codes(r))

    def test_ambiguity_not_resolved_by_longest_match(self):
        r=self.parse('tsa³³') # t+sa and zero onset+tsa after adding tsa
        self.inv['01']['rhymes'].add('tsa')
        r=self.parse('tsa³³')
        self.assertIn('AMBIGUOUS_ANALYSIS',self.codes(r))
        self.assertIsNone(r['syllables'][0]['selected'])

    def test_reference_mismatch_is_not_source_error(self):
        r=self.parse('ke³³')
        self.assertIn('ONSET_NOT_IN_DIALECT',self.codes(r))
        self.assertIn('RHYME_NOT_IN_DIALECT',self.codes(r))
        self.assertEqual(r['syllables'][0]['reference_match'],'outside_dialect_inventory')

    def test_manual_doubt_marker_is_preserved_and_named(self):
        result=self.parse('mu/?³³')
        self.assertEqual(result['raw'],'mu/?³³')
        self.assertIn('MANUAL_UNCERTAINTY',self.codes(result))
        self.assertEqual(result['annotations'][0]['span'], [2, 4])
        self.assertEqual(result['syllables'][0]['body_raw'], 'mu')

    def test_question_markers_are_annotations_and_keep_source_offsets(self):
        result = self.parse('mu[?]³³ / pu²¹/?')
        self.assertEqual([s['body_raw'] for s in result['syllables']], ['mu', 'pu'])
        self.assertEqual([s['branch_index'] for s in result['syllables']], [0, 1])
        self.assertEqual([s['span'] for s in result['syllables']], [[0, 7], [10, 14]])
        self.assertEqual(self.codes(self.parse('mu³³/?')), {'MANUAL_UNCERTAINTY'})
        self.assertEqual(self.codes(self.parse('/? [?] 【？】')), {'MANUAL_UNCERTAINTY', 'UNCERTAINTY_MARKER'})
        self.assertIn('MISSING_TONE', self.codes(self.parse('mu/?')))

    def test_tone_inventory_only_when_configured(self):
        self.assertFalse(self.parse('mu²¹')['syllables'][0]['tone_inventory_checked'])
        self.rules['tone_inventory_by_dialect']['01']=['33']
        self.assertIn('TONE_NOT_IN_REFERENCE',self.codes(self.parse('mu²¹')))
        self.assertIn('TONE_DIGIT_RANGE',self.codes(self.parse('mu⁶⁶')))

    def test_unknown_blank_and_invisible_and_question(self):
        self.assertEqual(self.parse('')['status'],'empty_unknown')
        self.assertIn('INVISIBLE_CHARACTER',self.codes(self.parse('mu³³\u200bpu²¹')))
        self.assertIn('UNCERTAINTY_MARKER',self.codes(self.parse('mu？³³')))
        self.assertIn('MISSING_TONE',self.codes(self.parse('mu')))

    def test_cli_log_bom_hashes_and_warning_exit(self):
        with tempfile.TemporaryDirectory() as td:
            folder=Path(td)
            for name,rows in [('v.csv',[['编号','词汇','1. 甲'],['002-1','天','mu3']]),
                              ('i.csv',[['语言点','m','lɡ','u'],['1. 甲','m','','u']])]:
                with (folder/name).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
            (folder/'rules.json').write_text(json.dumps(self.rules,ensure_ascii=False),encoding='utf-8')
            before={n:(folder/n).read_bytes() for n in ['v.csv','i.csv','rules.json']}
            argv=['--vocabulary',str(folder/'v.csv'),'--inventory',str(folder/'i.csv'),'--rules',str(folder/'rules.json'),'--output-dir',str(folder/'out'),'--fail-on-warning']
            with contextlib.redirect_stdout(io.StringIO()):code=p.main(argv)
            self.assertEqual(code,1)
            self.assertIn('WARNING ASCII_TONE_DIGITS',(folder/'out/warnings.log').read_text(encoding='utf-8'))
            self.assertIn('002-1',(folder/'out/warnings.log').read_text(encoding='utf-8'))
            self.assertTrue((folder/'out/warnings.csv').read_bytes().startswith(b'\xef\xbb\xbf'))
            self.assertEqual(before,{n:(folder/n).read_bytes() for n in before})
            summary=json.loads((folder/'out/summary.json').read_text(encoding='utf-8'))
            logs=(folder/'out/warnings.log').read_text(encoding='utf-8').splitlines()
            self.assertEqual(len(logs),summary['warning_count']+summary['reference_warning_count'])


if __name__=='__main__':unittest.main()
