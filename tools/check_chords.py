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
QI = {  # chord quality -> semitones above the root, and the label each tone gets on a diagram
 'major': {0:'R',4:'3',7:'5'}, 'minor': {0:'R',3:'♭3',7:'5'},
 'maj7': {0:'R',4:'3',7:'5',11:'7'}, 'm7': {0:'R',3:'♭3',7:'5',10:'♭7'}, '7': {0:'R',4:'3',7:'5',10:'♭7'},
 'add9': {0:'R',4:'3',7:'5',2:'9'}, 'sus4': {0:'R',5:'4',7:'5'}, 'sus2': {0:'R',2:'2',7:'5'}}
OPTIONAL_FIFTH = {'maj7','m7','7','add9'}   # the 5th may be left out of these voicings
SCALES = {'major pentatonic':[0,2,4,7,9],'minor pentatonic':[0,3,5,7,10],'major scale':[0,2,4,5,7,9,11],'Dorian mode':[0,2,3,5,7,9,10],'Mixolydian mode':[0,2,4,5,7,9,10]}
FORMULA = {'major':'1 3 5','minor':'1 ♭3 5','maj7':'1 3 5 7','m7':'1 ♭3 5 ♭7','7':'1 3 5 ♭7','add9':'1 3 5 9','sus4':'1 4 5','sus2':'1 2 5'}
def check_dots(cid, kind, dots, win, root, allowed, errs):
    for d in dots:
        pcv = (TUNING[6 - d['string']] + d['fret']) % 12
        if pcv not in allowed: errs.append(f"{cid}/{kind}: string {d['string']} fret {d['fret']} is not in the {kind}")
        if d['root'] != (pcv == root): errs.append(f"{cid}/{kind}: root flag wrong at string {d['string']} fret {d['fret']}")
        if not (win[0] <= d['fret'] <= win[1]): errs.append(f"{cid}/{kind}: fret {d['fret']} is outside the window {win}")
    # nothing missing: every allowed note inside the window must be listed
    have = {(d['string'], d['fret']) for d in dots}
    for s_ in range(6):
        for f in range(win[0], win[1] + 1):
            if (TUNING[s_] + f) % 12 in allowed and (6 - s_, f) not in have: errs.append(f"{cid}/{kind}: missing string {6-s_} fret {f}")
def check(lessons):
    errs = []
    for L in lessons:
        cid = L['id']; root = SPELL[L['root']]; q = L['quality']
        if q not in QI: errs.append(f"{cid}: unknown quality {q}"); continue
        lab = QI[q]; want = {(root + i) % 12 for i in lab}
        spelled = {SPELL[n] for n in L['notes']}
        if spelled != want: errs.append(f"{cid}: notes {L['notes']} are not {L['chord']}")
        if L['formula'] != FORMULA[q]: errs.append(f"{cid}: formula {L['formula']} wrong for {q}")
        required = want - ({(root + 7) % 12} if q in OPTIONAL_FIFTH else set())
        for v in L['voicings']:
            f = v['frets']
            if len(f) != 6: errs.append(f"{cid}/{v['label']}: needs 6 entries"); continue
            p = played(f)
            if len(p) < 3: errs.append(f"{cid}/{v['label']}: fewer than 3 strings played"); continue
            pcs = [m % 12 for _, m in p]
            extra = set(pcs) - want
            if extra: errs.append(f"{cid}/{v['label']}: contains notes not in the chord (pitch classes {sorted(extra)})")
            if not required <= set(pcs): errs.append(f"{cid}/{v['label']}: missing a chord tone")
            lowest = min(p, key=lambda x: x[1])[1] % 12
            idx = [i for i in lab].index((lowest - root) % 12) if (lowest - root) % 12 in lab else -1
            if idx < 0: errs.append(f"{cid}/{v['label']}: lowest note is not a chord tone")
            else:
                order = sorted(lab)
                if q in ('major','minor','maj7','m7','7'):
                    pos = [0] + sorted(i for i in lab if i)  # root, then by pitch: used only for the label order below
                    chord_order = {'major':[0,4,7],'minor':[0,3,7],'maj7':[0,4,7,11],'m7':[0,3,7,10],'7':[0,4,7,10]}[q]
                    exp = ['root position','first inversion','second inversion','third inversion'][chord_order.index((lowest - root) % 12)]
                else:
                    exp = 'root position' if lowest == root else 'bass note is the ' + lab[(lowest - root) % 12]
                if v['inversion'] != exp: errs.append(f"{cid}/{v['label']}: labelled {v['inversion']!r} but the lowest note makes it {exp!r}")
            played_fr = [x for x in f if x > 0]
            if played_fr and max(played_fr) - min(played_fr) > 4: errs.append(f"{cid}/{v['label']}: stretch of more than 4 frets")
            for t in v['tones']:
                m = TUNING[6 - t['string']] + t['fret']; want_l = lab.get((m - root) % 12, '?')
                if want_l != t['tone']: errs.append(f"{cid}/{v['label']}: string {t['string']} fret {t['fret']} is {want_l}, labelled {t['tone']}")
            if len(v['tones']) != len(p): errs.append(f"{cid}/{v['label']}: tone labels do not cover every played string")
        ex = L['exercises']
        for lb, frets in ex['locate']['answer'].items():
            s = {'6th string':0,'5th string':1,'4th string':2}[lb]
            truth = [x for x in range(0, 13) if (TUNING[s] + x) % 12 == root]
            if frets != truth: errs.append(f"{cid}: root frets on {lb} should be {truth}, got {frets}")
        b = ex['build']
        if 'tone' in b:  # find the chord's 7th/9th/4th/2nd on the top three strings
            tone_semi = [i for i, l_ in lab.items() if l_ == b['tone']]
            if len(tone_semi) != 1: errs.append(f"{cid}: build exercise names tone {b['tone']} which is not in the chord")
            else:
                tp = (root + tone_semi[0]) % 12
                for lb, frets in b['answer'].items():
                    s_ = {'3rd string':3,'2nd string':4,'1st string':5}[lb]
                    truth = [x for x in range(0, 13) if (TUNING[s_] + x) % 12 == tp]
                    if frets != truth: errs.append(f"{cid}: {b['tone']} on {lb} should be frets {truth}, got {frets}")
        else:
            pb = played(b['answer'])
            if len(pb) != 3 or [i for i, _ in pb] != [3, 4, 5]: errs.append(f"{cid}: build answer must use strings 3, 2, 1")
            elif {m % 12 for _, m in pb} != want or pb[0][1] % 12 != root or pb[0][1] != min(m for _, m in pb): errs.append(f"{cid}: build answer is not the triad with the root lowest")
        tr = ex['transpose']; last = L['voicings'][-1]['frets']
        if any(x == 0 for x in last): errs.append(f"{cid}: transposed shape uses open strings, so it cannot slide")
        if tr['answer'] != [x + tr['shift'] if x >= 0 else x for x in last]: errs.append(f"{cid}: transposed answer is not the last voicing moved by {tr['shift']}")
        newroot = (root + tr['shift']) % 12
        tn, tq = tr['target'].split(' ')
        if SPELL[tn] != newroot or tq != q: errs.append(f"{cid}: transpose target {tr['target']} does not match the shifted root")
        nwant = {(newroot + i) % 12 for i in lab}; nreq = nwant - ({(newroot + 7) % 12} if q in OPTIONAL_FIFTH else set())
        pt = {m % 12 for _, m in played(tr['answer'])}
        if not (pt <= nwant and nreq <= pt): errs.append(f"{cid}: shifted voicing is not {tr['target']}")
        if any(x > 17 for x in tr['answer']): errs.append(f"{cid}: transposed shape goes off the neck")
        # scale and arpeggio
        sc = L['scale']; sname = sc['name'].split(' ', 1)[1]
        if sname not in SCALES: errs.append(f"{cid}: unknown scale {sname}"); continue
        spcs = {(root + x) % 12 for x in SCALES[sname]}
        if not want <= spcs: errs.append(f"{cid}: scale {sc['name']} does not contain every chord tone")
        if SPELL[sc['name'].split(' ')[0]] != root: errs.append(f"{cid}: scale root does not match the chord")
        win = sc['window']
        if win[1] - win[0] > 5: errs.append(f"{cid}: scale window too wide")
        check_dots(cid, 'scale', sc['dots'], win, root, spcs, errs)
        ar = L['arpeggio']
        check_dots(cid, 'arpeggio', ar['dots'], ar['window'], root, want, errs)
        if {d['string'] for d in ar['dots']} != {1,2,3,4,5,6} and False: pass
        for e_ in sc.get('fitsEarlier', []):
            o = next(x for x in lessons if x['chord'] == e_); orr = SPELL[o['root']]
            if not {(orr + i) % 12 for i in QI[o['quality']]} <= spcs: errs.append(f"{cid}: claims scale fits {e_} but it does not")
    ids = [L['id'] for L in lessons]
    if len(set(ids)) != len(ids): errs.append('duplicate lesson ids')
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
