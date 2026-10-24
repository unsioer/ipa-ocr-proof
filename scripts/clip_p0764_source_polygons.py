"""Preserve logical quadrilaterals and clip display polygons to the real scan."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]
FOLDER=ROOT/'data/ocr/pages/p0764'


def clip_left(poly):
    result=[]
    for previous,current in zip(poly[-1:]+poly[:-1],poly):
        inside_previous=previous[0]>=0
        inside_current=current[0]>=0
        if inside_previous != inside_current:
            ratio=-previous[0]/(current[0]-previous[0])
            result.append([0.0,round(previous[1]+ratio*(current[1]-previous[1]),3)])
        if inside_current: result.append(current)
    return result


def main():
    path=FOLDER/'cells.jsonl'
    before=path.read_bytes()
    rows=[json.loads(s) for s in before.decode('utf-8').splitlines() if s.strip()]
    changes=[]
    original_values={r['record_id']:r['agent_candidate'] for r in rows}
    for r in rows:
        poly=r['polygon_image']
        if any(x<0 for x,y in poly):
            clipped=clip_left(poly)
            x0,y0,x1,y1=r['bbox_image']
            assert all(x0<=x<=x1 and y0<=y<=y1 for x,y in clipped)
            r.update(polygon_image_unclipped=poly,polygon_image=clipped,source_polygon_clipped=True,
                     layout_geometry_status='clipped_to_visible_scan; outer_boundary_uncertain')
            changes.append(dict(record_id=r['record_id'],field='polygon_image',old_value=poly,new_value=clipped,
                                reason='Logical table edge lies partly outside scan; exact left-edge clipping for display, retaining the uncut quadrilateral. No IPA or crop change.',
                                reviewer='agent:Codex-coordinator',revision_type='layout_coordinates',date='2026-10-24'))
    if changes:
        archive=FOLDER/'layout_history'
        archive.mkdir(exist_ok=True)
        snapshot=archive/('cells-before-clipping-'+hashlib.sha256(before).hexdigest()+'.jsonl')
        if snapshot.exists(): assert snapshot.read_bytes()==before
        else: snapshot.write_bytes(before)
        path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
        with (FOLDER/'layout_revisions.jsonl').open('a',encoding='utf-8') as f:
            for change in changes: f.write(json.dumps(change,ensure_ascii=False)+'\n')
        mpath=FOLDER/'manifest.json'
        m=json.loads(mpath.read_text(encoding='utf-8'))
        m['display_geometry_clipping']=dict(records=[c['record_id'] for c in changes],
                                           method='Polygon/scan intersection at x=0; uncut logical quadrilateral retained',
                                           history='layout_revisions.jsonl',source_geometry_exact=False)
        mpath.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    assert original_values=={r['record_id']:r['agent_candidate'] for r in rows}
    print(json.dumps(dict(clipped_records=len(changes),ipa_unchanged=True)))


if __name__=='__main__':main()
