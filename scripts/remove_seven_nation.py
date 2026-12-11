"""Seven Nation Army taken out everywhere (Alper, 12 Dec 2026: the sync was not right, he will look at it and we redo it).
The two exercises (`seven-nation-army` in Common beats, the children's song `seven-nation`) are kept in
scripts/removed/seven_nation.json with the places they were used, to bring back later.
Run from the repo root: python3 scripts/remove_seven_nation.py   (safe to run twice)"""
import json, os
P = 'exercises.json'; KEEP = 'scripts/removed/seven_nation.json'
d = json.load(open(P))
IDS = {'seven-nation-army', 'seven-nation'}
gone = [e for e in d['exercises'] if e['id'] in IDS]
used = []
def strip(o, path):
    """drop every list item that points at one of the ids (topic steps, path items, grooves, songs, easy)"""
    if isinstance(o, dict):
        for k, v in o.items(): strip(v, path + '/' + k)
    elif isinstance(o, list):
        keep = []
        for i, v in enumerate(o):
            ref = v if isinstance(v, str) else (v.get('ex') or v.get('e') or v.get('id')) if isinstance(v, dict) else None
            if ref in IDS and not (isinstance(v, dict) and v.get('cat')):
                used.append([path, i, v]); continue
            strip(v, path + f'[{i}]'); keep.append(v)
        o[:] = keep
d['exercises'] = [e for e in d['exercises'] if e['id'] not in IDS]
strip(d, '')
if gone:
    old = json.load(open(KEEP)) if os.path.exists(KEEP) else {}
    json.dump({"exercises": gone, "used": used + old.get('used', [])}, open(KEEP, 'w'), ensure_ascii=False, indent=1)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('removed', [e['id'] for e in gone], 'references', len(used))
