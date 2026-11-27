#!/usr/bin/env python3
"""Verifies every chord diagram and exercise answer in curriculum/chords.json against standard guitar tuning.
Independent of build_chords.py: it recomputes pitches from MIDI note numbers (E2 A2 D3 G3 B3 E4).
Usage: python3 tools/check_chords.py            (exit 1 if anything is wrong)
       python3 tools/check_chords.py --self-test (breaks a voicing on purpose and expects a failure)"""
import json, pathlib, re, sys, copy
ROOT = pathlib.Path(__file__).resolve().parent.parent
TUNING = [40, 45, 50, 55, 59, 64]  # strings 6..1
SPELL = {'C':0,'C♯':1,'D♭':1,'D':2,'D♯':3,'E♭':3,'E':4,'F':5,'F♯':6,'G♭':6,'G':7,'G♯':8,'A♭':8,'A':9,'A♯':10,'B♭':10,'B':11}
def played(frets): return [(i, TUNING[i]+f) for i, f in enumerate(frets) if f >= 0]
def check(lessons):
    errs = []
    for L in lessons:
        cid = L['id']; root = SPELL[L['root']]; minor = L['quality'] == 'minor'
        third = (root + (3 if minor else 4)) % 12; fifth = (root + 7) % 12
        want = {root, third, fifth}
        spelled = {SPELL[n] for n in L['notes']}
        if spelled != want: errs.append(f"{cid}: notes {L['notes']} are not the {L['chord']} triad")
        if L['formula'] != ('1 ♭3 5' if minor else '1 3 5'): errs.append(f"{cid}: formula {L['formula']} wrong for {L['quality']}")
        for v in L['voicings']:
            f = v['frets']
            if len(f) != 6: errs.append(f"{cid}/{v['label']}: needs 6 entries"); continue
            p = played(f)
            if len(p) < 3: errs.append(f"{cid}/{v['label']}: fewer than 3 strings played"); continue
            pcs = [m % 12 for _, m in p]
            extra = set(pcs) - want
            if extra: errs.append(f"{cid}/{v['label']}: contains notes not in the chord (pitch classes {sorted(extra)})")
            if set(pcs) != want: errs.append(f"{cid}/{v['label']}: missing a chord tone")
            lowest = min(p, key=lambda x: x[1])[1] % 12
            inv = 'root position' if lowest == root else 'first inversion' if lowest == third else 'second inversion' if lowest == fifth else '?'
            if v['inversion'] != inv: errs.append(f"{cid}/{v['label']}: labelled {v['inversion']} but the lowest note makes it {inv}")
            played_fr = [x for x in f if x > 0]
            if played_fr and max(played_fr) - min(played_fr) > 4: errs.append(f"{cid}/{v['label']}: stretch of more than 4 frets")
            for t in v['tones']:
                m = TUNING[6 - t['string']] + t['fret']; pcv = m % 12
                lab = 'R' if pcv == root else '3' if pcv == third else '5' if pcv == fifth else '?'
                if lab != t['tone']: errs.append(f"{cid}/{v['label']}: string {t['string']} fret {t['fret']} is {lab}, labelled {t['tone']}")
            if len(v['tones']) != len(p): errs.append(f"{cid}/{v['label']}: tone labels do not cover every played string")
        ex = L['exercises']
        for lab, frets in ex['locate']['answer'].items():
            s = {'6th string':0,'5th string':1,'4th string':2}[lab]
            truth = [x for x in range(0, 13) if (TUNING[s] + x) % 12 == root]
            if frets != truth: errs.append(f"{cid}: root frets on {lab} should be {truth}, got {frets}")
        b = ex['build']['answer']; pb = played(b)
        if len(pb) != 3 or [i for i, _ in pb] != [3, 4, 5]: errs.append(f"{cid}: build answer must use strings 3, 2, 1")
        elif {m % 12 for _, m in pb} != want or pb[0][1] % 12 != root or pb[0][1] != min(m for _, m in pb): errs.append(f"{cid}: build answer is not the triad with the root lowest")
        tr = ex['transpose']; last = L['voicings'][-1]['frets']
        if any(x == 0 for x in last): errs.append(f"{cid}: transposed shape uses open strings, so it cannot slide")
        if tr['answer'] != [x + tr['shift'] if x >= 0 else x for x in last]: errs.append(f"{cid}: transposed answer is not the last voicing moved by {tr['shift']}")
        newroot = (root + tr['shift']) % 12
        tn, tq = tr['target'].split(' ')
        if SPELL[tn] != newroot or tq != L['quality']: errs.append(f"{cid}: transpose target {tr['target']} does not match the shifted root")
        pt = [m % 12 for _, m in played(tr['answer'])]
        nthird = (newroot + (3 if minor else 4)) % 12
        if set(pt) != {newroot, nthird, (newroot + 7) % 12}: errs.append(f"{cid}: shifted voicing is not {tr['target']}")
        if min(tr['answer'] + [99]) < -1 or any(x > 17 for x in tr['answer']): errs.append(f"{cid}: transposed shape goes off the neck")
    return errs
def check_caged(steps):
    errs=[]
    want={0,4,7}
    for st in steps:
        f=st['frets'];pl=played(f);base=SPELL['C']
        pcs=[m%12 for _,m in pl]
        if set(pcs)!=want: errs.append(f"caged/{st['id']}: notes are not a C major triad (pitch classes {sorted(set(pcs))})")
        if st['tones']!=[{'string':6-i,'fret':x,'tone':'R' if (TUNING[i]+x)%12==0 else '3' if (TUNING[i]+x)%12==4 else '5'} for i,x in enumerate(f) if x>=0]:
            errs.append(f"caged/{st['id']}: tone labels do not match the frets")
        if not any((TUNING[i]+x)%12==0 for i,x in enumerate(f) if x>=0): errs.append(f"caged/{st['id']}: has no root")
        a=st['exercise']['answer'];sh=st['exercise']['shift']
        if a!=[x+sh if x>=0 else x for x in f]: errs.append(f"caged/{st['id']}: moved shape is not the original shifted by {sh}")
        if {m%12 for _,m in played(a)}!={2,6,9}: errs.append(f"caged/{st['id']}: moved shape is not D major")
    # the five shapes must cover the neck in order: each starts at or above where the previous one starts
    starts=[min(x for x in st['frets'] if x>=0) for st in steps]
    if starts!=sorted(starts): errs.append(f"caged: shapes are not ordered up the neck (starts {starts})")
    return errs
def main():
    lessons = json.loads((ROOT/'curriculum'/'chords.json').read_text())
    if '--self-test' in sys.argv:
        bad = copy.deepcopy(lessons); bad[0]['voicings'][0]['frets'][1] = 4  # C chord with a wrong fret
        e = check(bad)
        import importlib.util
        ns = {}; exec(open(ROOT/'tools'/'caged_data.py').read(), ns); cg = copy.deepcopy(ns['CAGED']); cg[1]['frets'][2] = 4
        e += check_caged(cg)
        print('self-test: found', len(e), 'problem(s) in the deliberately wrong diagram'); [print(' ', x) for x in e]
        sys.exit(0 if e else 1)
    errs = check(lessons)
    html0 = (ROOT/'app'/'fretwork.html').read_text()
    mc = re.search(r'/\*CAGED:BEGIN\*/const CAGED_STEPS=(.*?);/\*CAGED:END\*/', html0, re.S)
    if not mc: errs.append('app has no embedded CAGED steps (run tools/build_chords.py)')
    else: errs += check_caged(json.loads(mc.group(1)))
    html = (ROOT/'app'/'fretwork.html').read_text()
    m = re.search(r'/\*CHORDS:BEGIN\*/const CHORD_LESSONS=(.*?);/\*CHORDS:END\*/', html, re.S)
    if not m: errs.append('app/fretwork.html has no embedded curriculum (run tools/build_chords.py)')
    elif json.loads(m.group(1)) != lessons: errs.append('app/fretwork.html embeds an out-of-date curriculum (run tools/build_chords.py)')
    n = sum(len(L['voicings']) for L in lessons) + 0
    if errs:
        print('FAILED:'); [print(' -', e) for e in errs]; sys.exit(1)
    print(f'OK: {len(lessons)} chord lessons ({n} voicings) and 5 CAGED shapes verified against standard tuning')
main()
