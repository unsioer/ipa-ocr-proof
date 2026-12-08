import sys
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from postprocess_ipa import postprocess


class PostprocessingTests(unittest.TestCase):
    def test_greek_gamma_preserves_requested_target_in_rhyme_position(self):
        raw = 'kγ̠³³ γa²¹ kɣ³³ Γ'
        result = postprocess(raw)
        self.assertEqual(result['value'], 'kɣ̠³³ ɣa²¹ kɤ³³ Γ')
        replay = raw
        for change in reversed(result['changes']):
            start, end = change['span']
            self.assertEqual(raw[start:end], change['old'])
            replay = replay[:start] + change['new'] + replay[end:]
        self.assertEqual(replay, result['value'])

    def test_omega_exact_mapping(self):
        raw = 'ω̠³³ω Ω ɷ'
        result = postprocess(raw)
        self.assertEqual(result['value'], 'ɷ̠³³ɷ Ω ɷ')
        self.assertEqual([c['span'] for c in result['changes']], [[0, 1], [4, 5]])
        self.assertEqual(postprocess(result['value'])['changes'], [])

    def test_dental_n_exact_sequence(self):
        raw = 'n̪i33 ñ̪²¹ n n̩ ɲ ŋ̪ ȵ'
        result = postprocess(raw)
        expected = 'ȵi³³ ȵ̃²¹ n n̩ ɲ ŋ̪ ȵ'
        self.assertEqual(result['value'], expected)
        self.assertEqual(postprocess(expected)['value'], expected)
        replay = raw
        for change in reversed(result['changes']):
            start, end = change['span']
            self.assertEqual(raw[start:end], change['old'])
            replay = replay[:start] + change['new'] + replay[end:]
        self.assertEqual(replay, expected)

    def test_retroflex_lateral_in_rhyme_position(self):
        raw = 'ts̠‘ɭ̱33ɭa²¹tɭ‘ɭ⁵⁵ aɭ³³ ɭ̩³³ ʂɭ；ɭ⁵⁵'
        result = postprocess(raw, '16')
        expected = 'tʂ‘ʅ̠³³ɭa²¹tɭ‘ʅ⁵⁵ aɭ³³ ɭ̩³³ ʂɭ；ʅ⁵⁵'
        self.assertEqual(result['value'], expected)
        self.assertEqual(postprocess(expected, '16')['value'], expected)
        replay = raw
        for change in reversed(result['changes']):
            a,b = change['span']
            self.assertEqual(raw[a:b], change['old'])
            replay = replay[:a] + change['new'] + replay[b:]
        self.assertEqual(replay, expected)

    def test_ascii_tones_and_existing_capital_rules(self):
        raw='gA33kE²1mu̠ɯ̠55（共3个，PDF25，第2页）/?'
        r=postprocess(raw)
        self.assertEqual(r['value'],'ɡᴀ³³kᴇ²¹mɯ̠⁵⁵（共3个，PDF25，第2页）/?')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_ascii_numbers_outside_tones_are_preserved(self):
        for raw in ['123','第33页','PDF25','a1.2','[2]','（共3个）']:
            self.assertEqual(postprocess(raw)['value'],raw)
        self.assertEqual(postprocess('m̩33 bɣ21')['value'],'m̩³³ bɤ²¹')
        self.assertEqual(postprocess('rɜ33 ɐ21')['value'],'rɜ³³ ɐ²¹')

    def test_final_b_maps_only_in_pre_tone_position(self):
        raw='ba³³b³³mb̃2¹或tsb44（b是声母）; b ²¹; b1.2; mb'
        result=postprocess(raw)
        self.assertEqual(result['value'],'ba³³ɒ³³mɒ̃²¹或tsɒ⁴⁴（b是声母）; b ²¹; b1.2; mb')
        rebuilt=raw
        for change in reversed(result['changes']):
            start,end=change['span']
            self.assertEqual(raw[start:end],change['old'])
            rebuilt=rebuilt[:start]+change['new']+rebuilt[end:]
        self.assertEqual(rebuilt,result['value'])
        self.assertEqual(postprocess(rebuilt)['changes'],[])

    def test_macron_below_maps_back_to_0320(self):
        raw='a\u0331̃³³mu\u0331ɯ\u0320²¹s\u0331⁵⁵/?'
        r=postprocess(raw)
        self.assertEqual(r['value'],'a\u0320̃³³mɯ\u0320²¹ʂ⁵⁵/?')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_low_line_mixed_encodings_and_replay(self):
        raw='ã̠³³o̠²¹mu̠ɯ̠³³s̠⁵⁵/?'
        r=postprocess(raw)
        self.assertEqual(r['value'],'ã̠³³o̠²¹mɯ̠³³ʂ⁵⁵/?')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span']; self.assertEqual(raw[i:j],c['old']); rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_rhyme_onset_and_adjacent_syllables(self):
        self.assertEqual(postprocess('bɣ²¹ɣo³³ɣɣ³³')['value'], 'bɤ²¹ɣo³³ɣɤ³³')
        self.assertEqual(postprocess('ɣ³³')['value'],'ɤ³³')

    def test_preserve_marks_tones_alternatives_annotations(self):
        raw='k‘ɣ̠³³或ɣu²¹（ɣ声母说明）;gɣ⁵⁵'
        r=postprocess(raw)
        self.assertEqual(r['value'],'k‘ɤ̠³³或ɣu²¹（ɣ声母说明）;ɡɤ⁵⁵')
        self.assertEqual(len(r['changes']),3)
        self.assertTrue(r['warnings'])

    def test_idempotence_and_unresolved_fragments(self):
        raw='bɣ²¹;xyzɣ;?ɣ³³'
        r=postprocess(raw)
        self.assertEqual(r['value'],'bɤ²¹;xyzɣ;?ɣ³³')
        self.assertEqual(postprocess(r['value'])['value'],r['value'])
        self.assertEqual({w['code'] for w in r['warnings']}, {'GAMMA_WITHOUT_TONED_SYLLABLE','GAMMA_POSITION_UNRESOLVED'})

    def test_onset_remains_and_empty(self):
        for raw in ('ɣa³³','ɣo̠²¹','ɣu³³','ɣɯ³³','mu³³',''):
            self.assertEqual(postprocess(raw)['value'],raw.replace('\u0331','\u0320'))

    def test_reference_is_not_a_whitelist(self):
        self.assertEqual(postprocess('çɣ²¹tɕɣu²¹')['value'],'ɕɤ²¹tɕɤu²¹')
        self.assertEqual(postprocess('ɣε³³')['value'],'ɣɛ³³')
        self.assertEqual(postprocess('ɣε³³')['warnings'],[])

    def test_ascii_g_rule_and_pipeline_idempotence(self):
        raw='ŋg‘a̠³³gɣ²¹G/?'
        r=postprocess(raw)
        self.assertEqual(r['value'],'ŋɡ‘a̠³³ɡɤ²¹G/?')
        gchanges=[c for c in r['changes'] if c['rule_id']=='ascii_g_to_ipa_g_v1']
        self.assertEqual(len(gchanges),2)
        for change in gchanges:
            self.assertEqual(raw[change['span'][0]:change['span'][1]],'g')
        self.assertEqual(postprocess(r['value'])['value'],r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_new_letter_rules_preserve_all_marks_and_manual_doubt(self):
        raw='çA̠³³ E̠²¹ gɣ³³ /? o̧; a e Ç'
        r=postprocess(raw)
        self.assertEqual(r['value'],'ɕᴀ̠³³ ᴇ̠²¹ ɡɤ³³ /? o̧; a e Ç')
        for c in r['changes']:
            i,j=c['span']; self.assertEqual(raw[i:j],c['old'])
            self.assertEqual(r['value'][i:j],c['new'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_letter_rules_precede_positional_gamma_rule(self):
        r=postprocess('tɣA³³çɣE²¹')
        self.assertEqual(r['value'],'tɤᴀ³³ɕɤᴇ²¹')
        self.assertEqual(postprocess(r['value'])['value'],r['value'])

    def test_retracted_u_back_unrounded_sequence(self):
        raw='mu̠ɯ̠³³gɣ²¹/?'
        r=postprocess(raw)
        self.assertEqual(r['value'],'mɯ̠³³ɡɤ²¹/?')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_sequence_mapping_is_exact_and_repeated_prefix_is_idempotent(self):
        for raw in ('u̠ ɯ̠','uɯ̠','u̠ɯ','ɯ̠','u̠ɯ̠̃'):
            expected={'u̠ɯ̠̃':'ɯ̠̃','uɯ̠':'ɯ̠'}.get(raw,raw)
            self.assertEqual(postprocess(raw)['value'],expected.replace('\u0331','\u0320'))
        self.assertEqual(postprocess('u̠u̠ɯ̠³³')['value'],'ɯ̠³³')

    def test_sequence_mapping_disabled_if_reference_lists_it(self):
        reference=({}, {'01':{'rhymes':{'u̠ɯ̠'}}}, set(), set())
        with patch('postprocess_ipa.context',return_value=reference):
            self.assertEqual(postprocess('mu̠ɯ̠³³')['value'],'mu̠ɯ̠³³')

    def test_retracted_s_and_multiple_shortening_rules_keep_source_spans(self):
        raw='mu̠ɯ̠³³s̠ɣ²¹ts̠‘a̠⁵⁵/?'
        r=postprocess(raw)
        self.assertEqual(r['value'],'mɯ̠³³ʂɤ²¹tʂ‘a̠⁵⁵/?')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_retracted_s_mapping_does_not_strip_other_marks(self):
        self.assertEqual(postprocess('s̠̃²¹s̪³³s_⁵⁵S̠³³')['value'],'ʂ̃²¹s̪³³s_⁵⁵S̠³³')

    def test_iota_mapping_is_conditional_and_character_exact(self):
        raw='tʂɩ̠²¹ɩ‘⁵³/? ɪɿιi'
        r=postprocess(raw)
        self.assertEqual(r['value'],'tʂʅ̠²¹ʅ‘⁵³/? ɪɿιi')
        self.assertEqual(postprocess(r['value'])['changes'],[])
        with patch('postprocess_ipa.reference_has_rhyme_text',return_value=True):
            self.assertEqual(postprocess(raw)['value'],raw.replace('\u0331','\u0320'))

    def test_iota_mapping_source_spans_after_shortening(self):
        raw='mu̠ɯ̠³³s̠ɩ²¹'
        r=postprocess(raw);self.assertEqual(r['value'],'mɯ̠³³ʂʅ²¹')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])

    def test_plain_u_mapping_and_combined_retracted_prefixes(self):
        for raw,expected in [('uɯ³³','ɯ³³'),('uɯ̠²¹','ɯ̠²¹'),('uuɯ³³','ɯ³³'),
                             ('u̠uɯ̠³³','ɯ̠³³'),('uu̠ɯ̠³³','ɯ̠³³'),('uɯ̪̃³³/?','ɯ̪̃³³/?'),
                             ('u ɯ³³','u ɯ³³'),('u̠ɯ³³','u̠ɯ³³')]:
            r=postprocess(raw);self.assertEqual(r['value'],expected.replace('\u0331','\u0320'))
            self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_plain_u_mapping_revision_spans_remain_original(self):
        raw='guɯ³³s̠ɩ²¹mu̠ɯ̠³³/?'
        r=postprocess(raw);self.assertEqual(r['value'],'ɡɯ³³ʂʅ²¹mɯ̠³³/?')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])

    def test_syllabic_m_dot_changes_only_before_a_tone(self):
        raw = 'ṃ²¹ ṃ³³ ʔṃ̱⁵⁵ m̠̣²¹ ṃɤ¹³ ṇ²¹'
        result = postprocess(raw)
        self.assertEqual(result['value'], 'm̩²¹ m̩³³ ʔm̩̠⁵⁵ m̠̩²¹ ṃɤ¹³ ṇ²¹')
        rebuilt = raw
        for change in reversed(result['changes']):
            start, end = change['span']
            self.assertEqual(raw[start:end], change['old'])
            rebuilt = rebuilt[:start] + change['new'] + rebuilt[end:]
        self.assertEqual(rebuilt, result['value'])
        self.assertEqual(postprocess(rebuilt)['changes'], [])

    def test_r_colored_schwa_canonical_forms_keep_original_spans(self):
        for raw,expected in [('bɚ⁵⁵p‘ʊ²¹','bɚ⁵⁵p‘ʊ²¹'),('də˞³³','dɚ³³'),
                             ('tʂə\u0320˞⁵⁵','tʂɚ\u0320⁵⁵'),('ndə˞\u0320²¹','ndɚ\u0320²¹'),
                             ('ʑi²¹ də\u0331˞³³','ʑi²¹ dɚ\u0320³³'),('ɚ\u0320³³','ɚ\u0320³³')]:
            r=postprocess(raw);self.assertEqual(r['value'],expected)
            rebuilt=raw
            for c in reversed(r['changes']):
                i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
            self.assertEqual(rebuilt,r['value'])
            self.assertEqual(postprocess(r['value'])['changes'],[])

    def test_affricate_ligature_expansions_are_exact_and_replayable(self):
        raw='ʦa³³ ʨa²¹ ʧa³³ ʣa²¹ ʥa³³ ʤa²¹ ʦʣʣʨ'
        r=postprocess(raw)
        self.assertEqual(r['value'],'tsa³³ tɕa²¹ tʃa³³ dza²¹ dʑa³³ dʒa²¹ tsdzdztɕ')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(len([c for c in r['changes'] if c['rule_id'].endswith('_letter_pair_v1')]),10)
        self.assertEqual(postprocess(r['value'])['changes'],[])
        self.assertEqual(postprocess('tʂ‘a³³ ʥ')['value'],'tʂ‘a³³ dʑ')

    def test_expansion_spans_still_original_after_shortening(self):
        raw='mu\u0331ɯ\u0331³³ʦa⁵⁵s̠ʣ‘²¹'
        r=postprocess(raw)
        self.assertEqual(r['value'],'mɯ̠³³tsa⁵⁵ʂdz‘²¹')
        rebuilt=raw
        for c in reversed(r['changes']):
            i,j=c['span'];self.assertEqual(raw[i:j],c['old']);rebuilt=rebuilt[:i]+c['new']+rebuilt[j:]
        self.assertEqual(rebuilt,r['value'])
        self.assertEqual(postprocess(r['value'])['changes'],[])
