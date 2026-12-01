# -*- coding: utf-8 -*-
"""Independent AI revision layer; human review values always have precedence."""
import json
from postprocess_ipa import DENTAL_N_RULE, RHYME_L_RULE, postprocess


def apply_compatible_rules(value, dialect, rules):
    for change in reversed(postprocess(value, dialect)['changes']):
        if change['rule_id'] in rules:
            start, end = change['span']
            value = value[:start] + change['new'] + value[end:]
    return value


def attach_ai_revisions(records,path):
    if not path.exists():return 0
    return apply_ai_revisions(records, path.read_text(encoding='utf-8'))


def apply_ai_revisions(records, text):
    by_id={r['record_id']:r for r in records};applied=0;seen=set()
    for line in text.splitlines():
        if not line.strip():continue
        event=json.loads(line);rid=event['record_id'];eid=event['revision']
        if eid in seen:continue
        seen.add(eid);r=by_id.get(rid)
        if r is None:continue
        r.setdefault('historical_revisions',[]).append(dict(date=event['timestamp'],reviewer=event['reviewer'],layer='AI修订 · 目标音节对图核查，非人工确认',old_value=event['old_value'],new_value=event['value'],reason=event['note'],revision=eid,review_scope=event['review_scope'],evidence=event['evidence']))
        if r['base_fingerprint']!=event['base_fingerprint']:
            r.setdefault('issues',[]).append(dict(code='STALE_AI_REVISION',message='AI修订基于较早来源，仅保留历史，未用于当前值。'));continue
        current=r.get('postprocessed_value',r['base_value'])
        effective = event['value']
        compatible = {RHYME_L_RULE, DENTAL_N_RULE}.intersection(r.get('postprocessing', {}).get('rule_ids', ()))
        if (current != event['old_value'] and compatible
                and apply_compatible_rules(event['old_value'], r.get('dialect_id'), compatible) == current):
            effective = apply_compatible_rules(effective, r.get('dialect_id'), compatible)
        elif current!=event['old_value']:
            r.setdefault('issues',[]).append(dict(code='AI_REVISION_VALUE_CONFLICT',message='AI修订旧值与当前派生值不同，仅保留历史，未应用。'));continue
        r.setdefault('pre_ai_postprocessed_value',current)
        r['postprocessed_value']=effective
        for key in ('text_status','diacritic_status','tone_status'):r[key]=event[key]
        r['ai_revision']={k:event[k] for k in ['revision','reviewer','timestamp','review_scope']}
        r.setdefault('sources',[]).append(dict(method='AI修订（目标音节对图；非人工确认）',raw=event['value'],provenance='agent_visual_revision',revision=eid))
        r.setdefault('issues',[]).append(dict(code='AI_REVISION_PENDING_HUMAN',message='已应用AI局部修订，整格仍待人工确认；原OCR和人工历史保留。'))
        if event.get('additional_issue'):r['issues'].append(dict(code='AI_ADDITIONAL_ISSUE',message=event['additional_issue']))
        applied+=1
    return applied
