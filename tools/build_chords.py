#!/usr/bin/env python3
"""Builds curriculum/chords.json (the fixed, hand-listed chord curriculum) and embeds it in app/fretwork.html.
Voicings are written by hand below; tools/check_chords.py verifies them independently."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
OPEN = [4, 9, 2, 7, 11, 4]  # E A D G B e, pitch classes (standard tuning)
LETTERS = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def pc(name):
    n = LETTERS[name[0]]
    for ch in name[1:]:
        n += {'♯':1,'#':1,'♭':-1,'b':-1}[ch]
    return n % 12
def fr(s):  # 'x32010' style, '12' as 'a','b' not needed: use list form for 2-digit frets
    return [-1 if c == 'x' else int(c) for c in s]

# id, chord name, root, quality, notes, key function text, relation text, voicings [(label, frets)], progression, songwriting prompt
L = [
 ('c-major','C major','C','major',['C','E','G'],
  'In C major, C is the I chord, the home base everything else leans toward or away from.',
  'This is the first chord, so it becomes the reference. A major triad is the root, a major third above it (4 semitones), and a perfect fifth above it (7 semitones).',
  [('open',fr('x32010')),('open, bass note E',fr('032010')),('middle of the neck',fr('xx5558')),('high on the neck',[-1,-1,10,9,8,8])],
  'Fingerstyle: thumb on the 5th string (C), then fingers on strings 3, 2, 1 in turn. Repeat for 4 bars.',
  'Play the pattern and hum a melody over it using only C, E and G. Which note feels like home, and which one wants to move?'),
 ('a-minor','A minor','A','minor',['A','C','E'],
  'In C major, A minor is the vi chord, its relative minor. In A minor it is the i chord.',
  'A minor (A C E) and C major (C E G) share two notes, C and E. Only A and G differ, so moving between them is a small step and sounds smooth.',
  [('open',fr('x02210')),('open, bass note C',fr('x32210')),('middle of the neck',fr('x77555')),('high on the neck',[-1,12,10,9,10,12])],
  'Alternate C and A minor, two bars each, with a steady thumb bass: C on string 5, then A on string 5.',
  'Write four bars that start on C and settle on A minor. Notice how the mood changes while two notes stay the same.'),
 ('g-major','G major','G','major',['G','B','D'],
  'In C major, G is the V chord (the dominant), which pulls back to C. In G major it is the I chord.',
  'G major (G B D) shares no notes with C major (C E G) except G. Compare it with C and A minor: C to G is the strongest pull in the key.',
  [('open',fr('320003')),('open, bass note B',fr('x20003')),('open, bass note D',fr('xx0003')),('middle of the neck',[-1,-1,5,7,8,7])],
  'Play C | G | Am | G, one bar each, bass on the root of each chord.',
  'Take C | G | Am | G and change just one chord. How does it change the feeling of the whole loop?'),
 ('e-minor','E minor','E','minor',['E','G','B'],
  'In G major, E minor is the vi chord; in C major it is iii. In E minor it is i.',
  'E minor (E G B) and G major (G B D) share G and B, the same relative major and minor pairing as C and A minor.',
  [('open',fr('022000')),('open, bass note G',fr('322000')),('open, bass note B',fr('x22000')),('middle of the neck',fr('x75457'))],
  'Play Em | G | C | Am, thumb on the root, fingers rolling over strings 3, 2, 1.',
  'Write a verse that moves between Em and G only. Then add C as the lift into the chorus.'),
 ('d-major','D major','D','major',['D','F♯','A'],
  'In G major, D is the V chord. In D major it is I.',
  'D major (D F♯ A) is the V chord of G, the same relationship as G to C. Compare how G to C and D to G sound.',
  [('open',fr('xx0232')),('open, bass note F♯',fr('200232')),('open, bass note A',fr('x00232')),('middle of the neck',fr('x54775'))],
  'Play G | D | Em | C (a very common four-chord loop) and let the notes ring.',
  'Use G D Em C and write a new melody that lands on a chord tone at the start of each bar.'),
 ('a-major','A major','A','major',['A','C♯','E'],
  'In D major, A is the V chord. In A major it is I.',
  'A major (A C♯ E) differs from A minor (A C E) by one note: the third rises a semitone from C to C♯. That one note is what makes it major.',
  [('open',fr('x02220')),('open, bass note C♯',fr('x42220')),('open, bass note E',fr('002220')),('middle of the neck',fr('577655'))],
  'Play A | D | A | D, then try A | D | A | Am to hear what the changed third does.',
  'Write two bars on A major, then switch to A minor in bar three. Describe in words what the C♯ to C change does.'),
 ('e-major','E major','E','major',['E','G♯','B'],
  'In A major, E is the V chord. In E major it is I. It is also the V chord of A minor.',
  'E major (E G♯ B) differs from E minor (E G B) by one note, the third, just like A major and minor.',
  [('open',fr('022100')),('open, bass note G♯',fr('422100')),('open, bass note B',fr('x22100')),('middle of the neck',fr('x76454'))],
  'Play A | E | D | A, thumb on the root and fingers on the top strings.',
  'Take a riff you already know that uses E and rewrite it with E major swapped for E minor. Which one fits your song?'),
 ('d-minor','D minor','D','minor',['D','F','A'],
  'In C major, D minor is the ii chord. In A minor it is iv. In D minor it is i.',
  'D minor (D F A) differs from D major by one note, the third lowered from F♯ to F. It also sits between the chords you know: Am to Dm to E.',
  [('open',fr('xx0231')),('open, bass note F',fr('100231')),('open, bass note A',fr('x00231')),('middle of the neck',fr('x57765'))],
  'Play Am | Dm | Am | E, a classic minor-key turnaround, with a steady thumb bass.',
  'Write a short minor-key chorus with Am, Dm and E. What does the E major add that E minor would not?'),
]
def pcs(frets):
    return [(OPEN[i]+f)%12 for i,f in enumerate(frets) if f>=0]
def first_root_frets(root):
    r=pc(root);out={}
    for s,lab in [(0,'6th string'),(1,'5th string'),(2,'4th string')]:
        out[lab]=[f for f in range(0,13) if (OPEN[s]+f)%12==r]
    return out
def triad_on_top(rootpc,minor):
    t=[rootpc,(rootpc+(3 if minor else 4))%12,(rootpc+7)%12]
    best=None
    for f3 in range(0,13):
      for f2 in range(0,13):
        for f1 in range(0,13):
            fr3=[f3,f2,f1]
            ps=[(OPEN[3+i]+fr3[i])%12 for i in range(3)]
            if sorted(ps)==sorted(t) and ps[0]==rootpc:
                sp=max(fr3)-min(fr3)
                key=(sp,max(fr3))
                if best is None or key<best[0]:best=(key,fr3)
    return [-1,-1,-1]+best[1]
out=[]
for i,(cid,name,root,q,notes,func,rel,voic,prog,prompt) in enumerate(L):
    minor=q=='minor';rpc=pc(root)
    vs=[]
    for label,frets in voic:
        ps=pcs(frets);bass=ps[0]
        third=(rpc+(3 if minor else 4))%12
        inv=0 if bass==rpc else (1 if bass==third else 2)
        tones=[]
        k=0
        for si,f in enumerate(frets):
            if f<0: continue
            p=(OPEN[si]+f)%12
            tones.append({'string':6-si,'fret':f,'tone':'R' if p==rpc else (('♭3' if minor else '3') if p==third else '5')})
        vs.append({'label':label,'frets':frets,'inversion':['root position','first inversion','second inversion'][inv],'tones':tones})
    mov=voic[-1][1]
    shift=-2 if max(mov)>=10 else 2
    shifted=[f+shift if f>=0 else f for f in mov]
    nroot=[n for n,v in LETTERS.items() if v==(rpc+shift)%12]
    flat={0:'C',1:'D♭',2:'D',3:'E♭',4:'E',5:'F',6:'F♯',7:'G',8:'A♭',9:'A',10:'B♭',11:'B'}
    target=flat[(rpc+shift)%12]
    top=triad_on_top(rpc,minor)
    out.append({
      'id':cid,'order':i+1,'stage':'triads','chord':name,'quality':q,'root':root,
      'formula':'1 ♭3 5' if minor else '1 3 5','notes':notes,
      'theory':f"{name} is built from {', '.join(notes)}. The formula is {'root, minor third (3 semitones), perfect fifth (7 semitones)' if minor else 'root, major third (4 semitones), perfect fifth (7 semitones)'}. The third decides the mood: {'it is lowered, which gives the darker, minor sound.' if minor else 'it is the higher one, which gives the bright, major sound.'} Every voicing below uses only these three notes, in a different order or doubled. Which note is lowest decides the inversion.",
      'function':func,'relation':rel,'voicings':vs,
      'exercises':{
        'locate':{'prompt':f"Find every {root} on the 6th, 5th and 4th strings between the open string and the 12th fret. Say the note name out loud as you play each one.",'answer':first_root_frets(root)},
        'build':{'prompt':f"Without looking at the diagrams, build {name} on strings 3, 2 and 1 (G, B, high e) with the root as the lowest note. Then name each note you play.",'answer':top},
        'transpose':{'prompt':f"Take the last voicing (it has no open strings, so it can slide). Move it {abs(shift)} frets {'down' if shift<0 else 'up'}. What chord do you get?",'shift':shift,'answer':shifted,'target':f"{target} {q}"}
      },
      'apply':{'progression':prog,'prompt':prompt}
    })
TUNING_M=[40,45,50,55,59,64]
STRING_BASE=TUNING_M
exec(open(ROOT/'tools'/'chords_extra.py').read())
(ROOT/'curriculum').mkdir(exist_ok=True)
(ROOT/'curriculum'/'chords.json').write_text(json.dumps(out,indent=1,ensure_ascii=False)+'\n')
exec(open(ROOT/'tools'/'caged_data.py').read())
html=ROOT/'app'/'fretwork.html';s=html.read_text()
blob=json.dumps(out,ensure_ascii=False,separators=(',',':'))
new='/*CHORDS:BEGIN*/const CHORD_LESSONS='+blob+';/*CHORDS:END*/'
if '/*CHORDS:BEGIN*/' in s:
    s=re.sub(r'/\*CHORDS:BEGIN\*/.*?/\*CHORDS:END\*/',lambda m:new,s,flags=re.S)
    if '/*CAGED:BEGIN*/' in s:
        cnew='/*CAGED:BEGIN*/const CAGED_STEPS='+json.dumps(CAGED,ensure_ascii=False,separators=(',',':'))+';/*CAGED:END*/'
        s=re.sub(r'/\*CAGED:BEGIN\*/.*?/\*CAGED:END\*/',lambda m:cnew,s,flags=re.S)
    html.write_text(s)
    print('embedded',len(out),'chord lessons and',len(CAGED),'CAGED steps in app')
else:
    print('no markers in app yet; wrote curriculum/chords.json only')
