# One tone or two? Stumpf's question, played down his ladder of fusion.
# Each interval twice: first as two bare sine tones, then as two harmonic
# tones (12 partials, 1/k amplitudes). Just-intonation ratios over 220 Hz.
import numpy as np, wave
from fractions import Fraction as F
SR=44100; BASE=220.0
ladder=[('octave',F(2)),('fifth',F(3,2)),('fourth',F(4,3)),('major third',F(5,4)),
        ('minor sixth',F(8,5)),('tritone',F(45,32)),('major seventh',F(15,8)),('minor second',F(16,15))]
def tone(f,dur,harm):
    t=np.arange(int(SR*dur))/SR
    ks=range(1,13) if harm else [1]
    s=sum(np.sin(2*np.pi*f*k*t)/k for k in ks if f*k<SR/2)
    env=np.minimum(1,t/0.03)*np.minimum(1,(dur-t)/0.25)
    return s*env
out=[]
gap=np.zeros(int(SR*0.45))
for name,r in ladder:
    for harm in (False,True):
        x=tone(BASE,1.6,harm)+tone(BASE*float(r),1.6,harm)
        out+= [x/np.max(np.abs(x))*0.5, gap]
    out.append(np.zeros(int(SR*0.5)))
y=np.concatenate(out)
with wave.open('music/2026-12-03-one-tone-or-two.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
    w.writeframes((y*32767).astype(np.int16).tobytes())
print(len(y)/SR,'seconds')
