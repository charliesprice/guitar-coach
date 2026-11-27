# Executed by build_chords.py. Adds seventh-chord and extension lessons, then a scale and arpeggio for every lesson.
# Voicings are written by hand; check_chords.py verifies them independently against standard tuning.
TUNING_PC=OPEN
FLAT={0:'C',1:'D♭',2:'D',3:'E♭',4:'E',5:'F',6:'F♯',7:'G',8:'A♭',9:'A',10:'B♭',11:'B'}
QUAL={ # semitones from root -> label shown on diagrams, plus words
 'maj7':{'iv':[0,4,7,11],'lab':{0:'R',4:'3',7:'5',11:'7'},'formula':'1 3 5 7','stage':'sevenths','scale':('major scale',[0,2,4,5,7,9,11]),
   'why':'It is a major triad plus a major seventh, which sits one semitone below the root. That close, soft clash gives it a calm, dreamy sound.'},
 'm7':{'iv':[0,3,7,10],'lab':{0:'R',3:'♭3',7:'5',10:'♭7'},'formula':'1 ♭3 5 ♭7','stage':'sevenths','scale':('Dorian mode',[0,2,3,5,7,9,10]),
   'why':'It is a minor triad plus a minor seventh (10 semitones above the root). It sounds warm and relaxed, softer than a plain minor chord.'},
 '7':{'iv':[0,4,7,10],'lab':{0:'R',4:'3',7:'5',10:'♭7'},'formula':'1 3 5 ♭7','stage':'sevenths','scale':('Mixolydian mode',[0,2,4,5,7,9,10]),
   'why':'It is a major triad plus a minor seventh. The third and the seventh are a tritone apart, which creates tension that wants to resolve. That pull is why a 7 chord leads so strongly to the chord a fourth above it.'},
 'add9':{'iv':[0,4,7,2],'lab':{0:'R',4:'3',7:'5',2:'9'},'formula':'1 3 5 9','stage':'extensions','scale':('major pentatonic',[0,2,4,7,9]),
   'why':'It is a major triad plus the 9th, which is the 2nd note of the scale one octave up. The extra note adds shimmer without changing the basic major sound.'},
 'sus4':{'iv':[0,5,7],'lab':{0:'R',5:'4',7:'5'},'formula':'1 4 5','stage':'extensions','scale':('Mixolydian mode',[0,2,4,5,7,9,10]),
   'why':'The third is replaced by the 4th, so the chord is neither major nor minor. It sounds unresolved and often falls back to the plain major chord.'},
 'sus2':{'iv':[0,2,7],'lab':{0:'R',2:'2',7:'5'},'formula':'1 2 5','stage':'extensions','scale':('Mixolydian mode',[0,2,4,5,7,9,10]),
   'why':'The third is replaced by the 2nd, so it is open and ambiguous, neither major nor minor.'}}
DEG={0:'1',1:'♭2',2:'2',3:'♭3',4:'3',5:'4',6:'♭5',7:'5',8:'♭6',9:'6',10:'♭7',11:'7'}
def _v(*a): return [(l, f) for l, f in a]
X=-1
L2=[
 ('c-maj7','Cmaj7','C','maj7',['C','E','G','B'],
  'In C major, Cmaj7 is the I chord with its color note. In G major it is the IV chord.',
  'Cmaj7 is the C major chord you know with one added note, B, one fret below the root. Compare x32010 with x32000: only one finger lifts.',
  [('open',[X,3,2,0,0,0]),('open, bass note E',[0,3,2,0,0,0]),('middle of the neck',[8,7,5,5,5,7]),('high on the neck',[8,10,9,9,8,8])],
  'Fingerstyle: play C then Cmaj7 two bars each, keeping the thumb on the 5th string. Listen to how the top note changes.',
  'Write a two-chord loop that goes from C to Cmaj7. What mood does the B add?'),
 ('a-min7','Am7','A','m7',['A','C','E','G'],
  'In C major, Am7 is the vi chord. In A minor it is the i chord.',
  'Am7 is A minor with a G added. It also holds every note of C major (C E G) plus A, so it shares the C major triad with the first chord you learned.',
  [('open',[X,0,2,0,1,0]),('open, bass note C',[X,3,2,2,1,3]),('middle of the neck',[5,7,5,5,5,5]),('high on the neck',[X,12,10,12,10,12])],
  'Alternate Am7 and Cmaj7, two bars each. They share three notes (C, E and G), so the move is tiny.',
  'Take a minor-key riff you like and swap one Am for Am7. What changes?'),
 ('g-7','G7','G','7',['G','B','D','F'],
  'In C major, G7 is the V7 chord. It pulls strongly back to C.',
  'G7 is G major with an F added. The B and F inside it are a tritone, and both want to move: B up to C and F down to E, the two notes of C major.',
  [('open',[3,2,0,0,0,1]),('open, bass note B',[X,2,0,0,0,1]),('middle of the neck',[X,X,5,7,6,7]),('high on the neck',[X,10,9,10,8,10])],
  'Play G7 then C, one bar each. Notice how the F falls to E and the B rises to C.',
  'Write a short phrase that ends G7 then C. Then try ending it on G7 and stop. What does the unresolved chord feel like?'),
 ('e-min7','Em7','E','m7',['E','G','B','D'],
  'In G major, Em7 is the vi chord. In C major it is the iii chord.',
  'Em7 is E minor with a D added. It contains G major (G B D) as its top three notes, so Em7 and G are close cousins.',
  [('open',[0,2,0,0,0,0]),('open, bass note G',[3,2,0,0,0,0]),('middle of the neck',[X,7,5,7,5,7]),('high on the neck',[12,10,9,9,12,10])],
  'Alternate Em7 and G, two bars each. Hear how little changes.',
  'Use Em7 where you used Em in an earlier idea. Does the song feel more open?'),
 ('d-min7','Dm7','D','m7',['D','F','A','C'],
  'In C major, Dm7 is the ii chord, and ii–V–I is the most common move in the key.',
  'Dm7 is D minor with a C added. It contains F major (F A C) as its top three notes. Compare it with G7 and Cmaj7 to hear ii–V–I.',
  [('open',[X,X,0,2,1,1]),('open, bass note F',[1,0,0,2,1,1]),('middle of the neck',[X,5,7,5,6,5]),('high on the neck',[10,8,10,10,10,8])],
  'Play Dm7 | G7 | Cmaj7 | Cmaj7, one bar each. This is a ii–V–I in C.',
  'Write a verse over Dm7 G7 Cmaj7. Which chord feels like arriving?'),
 ('d-7','D7','D','7',['D','F♯','A','C'],
  'In G major, D7 is the V7 chord. It pulls toward G.',
  'D7 is D major with a C added. Just as G7 leads to C, D7 leads to G. This is the same pattern a fourth higher, so one idea works in every key.',
  [('open',[X,X,0,2,1,2]),('open, bass note F♯',[2,0,0,2,1,2]),('middle of the neck',[X,5,4,5,7,5]),('high on the neck',[10,9,10,11,10,8])],
  'Play D7 | G | D7 | G with a steady thumb. Compare this pull with G7 to C.',
  'Take a G chord in a song and approach it with D7 first. Does it land harder?'),
 ('c-add9','Cadd9','C','add9',['C','E','G','D'],
  'In C major, Cadd9 stands in for the I chord. In G major it is the IV chord.',
  'Cadd9 is C major with D added. Many players use it in place of plain C because it is easy to reach from G and Em.',
  [('open',[X,3,0,0,1,0]),('open, bass note E',[0,3,0,0,1,0]),('middle of the neck',[8,5,5,5,5,8]),('high on the neck',[8,10,10,9,8,10])],
  'Play G | Em | Cadd9 | D, thumb on the root, letting the top strings ring.',
  'Write a chorus on G, Em, Cadd9 and D. Where does the added D shimmer most?'),
 ('d-sus4','Dsus4','D','sus4',['D','G','A'],
  'In G major, Dsus4 delays the V chord. It resolves to D major.',
  'Dsus4 moves one note from D major: F♯ goes up a semitone to G. Play D, then Dsus4, then D: the suspension and the release.',
  [('open',[X,X,0,2,3,3]),('open, bass note G',[3,0,0,0,3,3]),('middle of the neck',[X,5,5,7,8,5]),('high on the neck',[10,10,12,12,10,10])],
  'Play D | Dsus4 | D | Dsus4, then add G. Feel the tension and release.',
  'Write a bar that goes D, Dsus4, D and let it resolve into G. Describe the tension in words.'),
 ('a-sus2','Asus2','A','sus2',['A','B','E'],
  'In D major, Asus2 colors the V chord. In A major it is a color chord on I.',
  'Asus2 replaces the third of A major with B. Play A, Asus2 and Am: the major third, none, and the minor third are three moods on one root.',
  [('open',[X,0,2,2,0,0]),('open, bass note B',[X,2,2,2,0,0]),('middle of the neck',[5,7,7,4,5,5]),('high on the neck',[X,12,9,9,10,12])],
  'Fingerstyle: Asus2 | A | Asus2 | Am, thumb on the 5th string.',
  'Write a bar on Asus2 and decide, by ear, whether it wants to go to A or Am.')]
def _tones(frets,root,lab):
    return [{'string':6-si,'fret':f,'tone':lab[(OPEN[si]+f-root)%12]} for si,f in enumerate(frets) if f>=0]
for k,(cid,name,rt,q,notes,func,rel,voic,prog,prompt) in enumerate(L2):
    Q=QUAL[q];r=pc(rt);iv=Q['iv']
    vs=[]
    for label,fr_ in voic:
        pl=[(si,f) for si,f in enumerate(fr_) if f>=0]
        low=min(pl,key=lambda x:TUNING_M[x[0]]+x[1]);b=(TUNING_M[low[0]]+low[1]-r)%12
        idx=iv.index(b)
        if q in ('maj7','m7','7'): inv=['root position','first inversion','second inversion','third inversion'][idx]
        else: inv='root position' if idx==0 else 'bass note is the '+Q['lab'][b]
        vs.append({'label':label,'frets':fr_,'inversion':inv,'tones':_tones(fr_,r,Q['lab'])})
    mov=voic[-1][1];shift=-2 if max(mov)>=10 else 2;shifted=[f+shift if f>=0 else f for f in mov]
    suffix={'maj7':'maj7','m7':'m7','7':'7','add9':'add9','sus4':'sus4','sus2':'sus2'}[q]
    tone_name={'maj7':'7th','m7':'7th','7':'7th','add9':'9th','sus4':'4th','sus2':'2nd'}[q]
    tonelab={'maj7':'7','m7':'♭7','7':'♭7','add9':'9','sus4':'4','sus2':'2'}[q]
    semi={'maj7':11,'m7':10,'7':10,'add9':2,'sus4':5,'sus2':2}[q]
    tonefrets={lab:[f for f in range(0,13) if (TUNING_PC[s_]+f)%12==(r+semi)%12] for s_,lab in [(3,'3rd string'),(4,'2nd string'),(5,'1st string')]}
    out.append({'id':cid,'order':len(out)+1,'stage':Q['stage'],'chord':name,'quality':q,'root':rt,'formula':Q['formula'],'notes':notes,
      'theory':f"{name} is built from {', '.join(notes)}. The formula is {Q['formula']}. {Q['why']} Every voicing below uses only these notes. Some leave out the 5th, which is the least important note.",
      'function':func,'relation':rel,'voicings':vs,
      'exercises':{
        'locate':{'prompt':f"Find every {rt} on the 6th, 5th and 4th strings between the open string and the 12th fret. Say the note name out loud as you play each one.",'answer':first_root_frets(rt)},
        'build':{'prompt':f"The {tone_name} of {name} is {FLAT[(r+semi)%12] if '♭' in notes[-1] else notes[-1]}. Find that note on the 3rd, 2nd and 1st strings. Which frets give it?",'tone':tonelab,'answer':tonefrets},
        'transpose':{'prompt':f"Take the last voicing (it has no open strings, so it can slide). Move it {abs(shift)} frets {'down' if shift<0 else 'up'}. What chord do you get?",'shift':shift,'answer':shifted,'target':f"{FLAT[(r+shift)%12]} {suffix}"}},
      'apply':{'progression':prog,'prompt':prompt}})
TUNING_PC=OPEN
# fix the 'build' prompt note names: use the actual note of the chord's tone
for e in out:
    if e['quality'] in QUAL and 'tone' in e['exercises']['build']:
        qq=e['quality'];t=e['notes'][1] if qq in ('sus4','sus2') else e['notes'][3]
        tn={'maj7':'7th','m7':'7th','7':'7th','add9':'9th','sus4':'4th','sus2':'2nd'}[qq]
        e['exercises']['build']['prompt']=f"The {tn} of {e['chord']} is {t}. Find that note on the 3rd, 2nd and 1st strings. Which frets give it?"
# ---- scale and arpeggio of the day, tied to each lesson's chord ----
ALLQ=dict(QUAL);ALLQ['major']={'iv':[0,4,7],'scale':('major pentatonic',[0,2,4,7,9])};ALLQ['minor']={'iv':[0,3,7],'scale':('minor pentatonic',[0,3,5,7,10])}
def _window(r):
    r6=(r-OPEN[0])%12  # fret of the root on the 6th string
    lo=r6-1 if r6>=2 else 0
    if lo+4>14: lo=max(0,r6-12-1) if r6>=12 else lo
    return lo,lo+4
def _dots(window,pcset,r):
    lo,hi=window;d=[]
    for si in range(6):
        for f in range(lo,hi+1):
            p=(OPEN[si]+f)%12
            if p in pcset: d.append({'string':6-si,'fret':f,'degree':DEG[(p-r)%12],'root':p==r})
    return d
for i,e in enumerate(out):
    r=pc(e['root']);sname,sint=ALLQ[e['quality']]['scale']
    win=_window(r)
    scale_pcs={(r+x)%12 for x in sint};arp_pcs={(r+x)%12 for x in ALLQ[e['quality']]['iv']}
    prior=[o['chord'] for o in out[:i] if {(pc(o['root'])+x)%12 for x in ALLQ[o['quality']]['iv']}<=scale_pcs]
    notes_scale=[FLAT[(r+x)%12] for x in sint]
    e['scale']={'name':f"{e['root']} {sname}",'formula':' '.join(DEG[x] for x in sint),'notes':notes_scale,'window':list(win),'dots':_dots(win,scale_pcs,r),
      'explain':f"A {sname} is a set of notes that sound good together over this chord. {e['root']} {sname} uses {', '.join(notes_scale)}, built with the degrees {' '.join(DEG[x] for x in sint)}. Every note of {e['chord']} is inside it, so you can use it to improvise or write melodies over the chord."+(f" It also contains the chords you already learned: {', '.join(prior)}." if prior else ''),
      'exercise':f"Play the pattern from the lowest fret to the highest and back, on every string, saying each note's degree. Then play only the root notes. Where does the pattern sit on the neck? Frets {win[0]} to {win[1]}.",'fitsEarlier':prior}
    e['arpeggio']={'name':f"{e['chord']} arpeggio",'window':list(win),'dots':_dots(win,arp_pcs,r),
      'explain':f"An arpeggio plays the notes of the chord one at a time instead of together. In this pattern the chord tones of {e['chord']} ({', '.join(e['notes'])}) sit within frets {win[0]} to {win[1]}, right next to the scale above. The arpeggio is the skeleton of the scale.",
      'exercise':"Play the chord tones from the lowest string up, then back down, slowly and evenly. Then play the chord, then its arpeggio, and hear that they use the same notes."}
