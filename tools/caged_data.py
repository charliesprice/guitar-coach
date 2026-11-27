# CAGED in the key of C: the five open-chord shapes, each moved up the neck so they link end to end.
# Written by hand. check_chords.py recomputes every note from standard tuning.
_sh=[
 ('c-shape','C shape','C',[-1,3,2,0,1,0],'The open C chord. This is where the system starts.',
  'The C shape holds C E G with the root on the 5th string. Learn it first because you already know it.'),
 ('a-shape','A shape','A',[-1,3,5,5,5,3],'The A major chord moved up so its root lands on C (the 5th string, 3rd fret).',
  'This is the open A major shape x02220 slid up three frets with a barre. It sits just above the C shape: both have the root on the 5th string, so you can slide between them.'),
 ('g-shape','G shape','G',[8,7,5,5,5,8],'The G major chord moved up so its root lands on C (the 6th string, 8th fret).',
  'This is the open G shape 320003 stretched up the neck. It overlaps the A shape: the G and C strings share notes with it.'),
 ('e-shape','E shape','E',[8,10,10,9,8,8],'The E major chord as a barre, root on the 6th string at the 8th fret.',
  'This is the open E shape 022100 with a barre. It is the most common barre chord and it links the G shape below to the D shape above.'),
 ('d-shape','D shape','D',[-1,-1,10,12,13,12],'The D major chord moved up so its root lands on C (the 4th string, 10th fret).',
  'This is the open D shape xx0232 slid up the neck. After this shape, the pattern repeats an octave higher, back to the C shape at the 12th fret.')]
OPEN_=[4,9,2,7,11,4]
def _tones(fr):
    out=[]
    for si,f in enumerate(fr):
        if f<0: continue
        p=(OPEN_[si]+f)%12
        out.append({'string':6-si,'fret':f,'tone':'R' if p==0 else ('3' if p==4 else '5')})
    return out
CAGED=[]
for i,(cid,name,orig,fr_,blurb,rel) in enumerate(_sh):
    span=[f for f in fr_ if f>=0]
    CAGED.append({'id':cid,'order':i+1,'shape':name,'origin':orig,'key':'C major','frets':fr_,'tones':_tones(fr_),'region':'frets %d to %d'%(min(span),max(span)),
      'blurb':blurb,'relation':rel,
      'exercise':{'prompt':'Move this same shape so the chord is D major (up 2 frets). Open strings become part of a barre. Which frets do you play?','shift':2,'answer':[f+2 if f>=0 else f for f in fr_],'target':'D major'},
      'active':'Play the shape, then name each note out loud (root, third, fifth). Then find the same root note one shape up.'})
