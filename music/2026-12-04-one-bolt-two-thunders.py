# One bolt, two thunders.
# A lightning channel is a crooked line, kilometres long, that heats at
# (nearly) one instant. Every few metres of it gives off a little shock, an
# N-wave. The thunder you hear is those shocks arriving in order of distance:
# the bolt's shape, unfolded into time. So one bolt makes a different thunder
# for everyone who hears it.
#
# Model (simple, my own choices):
#  - channel: a 3D walk from 5 km up down to the ground, 4 m steps, each step
#    bending ~16 deg from the last (Few's measured mean tortuosity), with a
#    downward pull. One branch-free stroke.
#  - each step emits an N-wave whose length comes from a "relaxation radius"
#    R0 (few metres, lognormal): period ~ 2.6*R0/c (Few 1969), so most energy
#    lands near 40-120 Hz.
#  - spreading 1/r; distance stretches each N-wave a little and air takes the
#    highs (a gaussian smear that widens with r). No refraction, no ground,
#    no wind; those matter a lot in real thunder and are left out.
#  - the listener hears nothing at t=0: the flash is silent here.
import numpy as np, wave
rng=np.random.default_rng(20261204)
SR=22050; C=343.0

def channel(top=5000.0, step=4.0, bend=np.radians(16)):
    p=np.array([0.0,0.0,top]); d=np.array([0.0,0.0,-1.0]); pts=[p.copy()]
    while p[2]>0:
        # perturb direction by ~bend, then pull gently downward
        q=rng.normal(size=3); q-=q.dot(d)*d; q/=np.linalg.norm(q)
        a=abs(rng.normal(0,bend*1.25))
        d=np.cos(a)*d+np.sin(a)*q
        d+=np.array([0,0,-0.06]); d/=np.linalg.norm(d)
        p=p+step*d; pts.append(p.copy())
    return np.array(pts)

def n_wave(T):
    n=max(3,int(T*SR)); t=np.linspace(1,-1,n); return t

def hear(pts, ear, dur=None):
    mids=(pts[1:]+pts[:-1])/2
    r=np.linalg.norm(mids-ear,axis=1)
    t=r/C; t0=t.min()
    L=int((t.max()-t0+1.5)*SR) if dur is None else int(dur*SR)
    R0=np.exp(rng.normal(np.log(3.0),0.35,len(mids)))
    # N-waves lengthen a little with distance; air smears them by distance band
    # (the highs go first)
    y=np.zeros(L)
    bands=np.linspace(r.min(),r.max()+1,9)
    for lo,hi in zip(bands[:-1],bands[1:]):
        m=(r>=lo)&(r<hi)
        if not m.any(): continue
        seg=np.zeros(L)
        for ri,ti,R in zip(r[m],t[m],R0[m]):
            T=2.6*R/C*(1+0.12*np.log(ri/100)); w=n_wave(T)/ri
            i=int((ti-t0+0.25)*SR)
            if i+len(w)<L: seg[i:i+len(w)]+=w
        sig=0.00013*(((lo+hi)/2)/1000)**0.75   # gaussian smear: -3 dB near 1 kHz at 1 km, ~300 Hz at 5 km
        k=np.arange(-4*sig*SR,4*sig*SR+1)/SR
        g=np.exp(-k**2/(2*sig**2)); g/=g.sum()
        y+=np.convolve(seg,g,'same')
    return y, r, t-t0, mids

def broadside_check(y, r, tt, mids, ear, pts):
    # at the loudest moment, which way do the arriving segments lie?
    env=np.convolve(np.abs(y),np.ones(int(0.05*SR))/int(0.05*SR),'same')
    tpk=np.argmax(env)/SR-0.25
    m=np.abs(tt-tpk)<0.05
    seg=(pts[1:]-pts[:-1])[m]; los=(mids[m]-ear); los/=np.linalg.norm(los,axis=1)[:,None]
    segu=seg/np.linalg.norm(seg,axis=1)[:,None]
    ang=np.degrees(np.arccos(np.abs((segu*los).sum(1))))
    return tpk, m.sum()*4.0, ang.mean()

pts=channel()
L=np.sum(np.linalg.norm(np.diff(pts,axis=0),axis=1))
print(f'channel: {len(pts)-1} steps, {L/1000:.2f} km of path, foot at x={pts[-1,0]:.0f} y={pts[-1,1]:.0f}')
ears={'near, 1.5 km east':np.array([1500.0,0,1.7]),
      'far, 7 km west':np.array([-7000.0,300,1.7])}
clips=[]
for name,ear in ears.items():
    y,r,tt,mids=hear(pts,ear)
    tpk,length,ang=broadside_check(y,r,tt,mids,ear,pts)
    # sum of all segments' angles for comparison
    los=(mids-ear); los/=np.linalg.norm(los,axis=1)[:,None]
    sd=np.diff(pts,axis=0); sd/=np.linalg.norm(sd,axis=1)[:,None]
    allang=np.degrees(np.arccos(np.abs((sd*los).sum(1)))).mean()
    print(f'{name}: first sound after {r.min()/C:.1f} s, thunder lasts {tt.max():.1f} s; '
          f'loudest at +{tpk:.2f} s, from {length:.0f} m of channel arriving within 0.1 s, '
          f'lying {ang:.0f} deg off the line of sight (channel average {allang:.0f})')
    # much of the model's energy sits below 20 Hz (long straight runs add up
    # coherently, like one long slow N-wave). Speakers can't play it, so the
    # file keeps only what can be heard; the numbers above use everything.
    from scipy.signal import butter, sosfiltfilt
    ya=sosfiltfilt(butter(4,25,'highpass',fs=SR,output='sos'),y)
    ya=ya/np.max(np.abs(ya))*0.8
    clips.append(ya); clips.append(np.zeros(int(SR*1.5)))
    # arrival histogram: metres of channel per 0.25 s
    h,_=np.histogram(tt,bins=np.arange(0,tt.max()+0.25,0.25))
    print('   ',''.join(' .:-=+*#%@'[min(9,int(c*9/h.max()))] for c in h))
    # across the whole thunder: in each 20 ms, does loudness go with broadside-ness?
    W=int(0.02*SR); n=len(y)//W
    e=np.array([np.sqrt(np.mean(y[k*W:(k+1)*W]**2)) for k in range(n)])
    cosab=np.abs((sd*los).sum(1)); side=[]
    for k in range(n):
        m=(tt>=k*0.02-0.25)&(tt<(k+1)*0.02-0.25)
        side.append(1-cosab[m].mean() if m.any() else np.nan)
    side=np.array(side); ok=~np.isnan(side)&(e>0)
    metres=np.array([4.0*((tt>=k*0.02-0.25)&(tt<(k+1)*0.02-0.25)).sum() for k in range(n)])
    near=np.array([(1/r[(tt>=k*0.02-0.25)&(tt<(k+1)*0.02-0.25)]).mean() if ok[k] else 0 for k in range(n)])
    cc=lambda a,b: np.corrcoef(a[ok],b[ok])[0,1]
    print(f'    per 20 ms, loudness against: side-on-ness r={cc(e,side):.2f}, '
          f'metres of channel arriving r={cc(e,metres):.2f}, metres/distance r={cc(e,metres*near):.2f}')
y=np.concatenate(clips)
with wave.open('music/2026-12-04-one-bolt-two-thunders.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
    w.writeframes((y*32767).astype(np.int16).tobytes())
print(f'{len(y)/SR:.1f} seconds')
