"""A stone thrown across a frozen lake, from the plate equation.
Floating ice sheet (Timoshenko-Mindlin: bending + shear + rotary inertia), water below, air above.
Each bounce is a half-sine tap. I solve for the air pressure at a listener's ear. No sound effects,
no envelopes drawn by hand: the chirp is whatever the ice does.
usage: python3 2026-12-20-a-stone-across-the-ice.py   -> .wav and .png beside it"""
import os, wave
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.special import j0
from scipy.optimize import brentq
os.environ.setdefault('MPLCONFIGDIR', os.environ.get('TMPDIR', '/tmp'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = os.path.splitext(os.path.abspath(__file__))[0]
FS = 44100
E, NU, RI, ETA = 9.0e9, .33, 917., .003      # ice; ETA is a guess at the loss
RW, CW, RA, CA, G = 1000., 1403., 1.34, 325., 9.81   # water; air near -10 C
EPS = 3.0

def plate(k, w, h, eta=ETA):
    Ec = E*(1-1j*eta) if eta else E
    D = Ec*h**3/12/(1-NU**2); S = 5/6*Ec/2/(1+NU)*h
    return S*k*k - RI*h*w*w - (S*k)**2/(D*k*k + S - RI*h**3/12*w*w)

def kpole(w, h):                              # lossless free wave, no air
    f = lambda k: plate(k, w, h, 0) + RW*G - w*w*RW/np.sqrt(k*k-(w/CW)**2)
    return brentq(f, w/CW*1.0001+1e-6, 60/h+w/300)

def coincidence(h):                           # ice wave exactly as fast as sound in air
    return brentq(lambda f: 2*np.pi*f/kpole(2*np.pi*f, h) - CA, 2/h, 200/h)

def greens(h, rs, T=2.0, fmax=14000, z=1.6, tau=1.6e-4, dk=.006):
    """Pressure at the ear for a unit-impulse tap at each distance in rs."""
    rs = np.asarray(rs, float); n = int(T*FS); f = np.arange(n//2+1)/T
    P = np.zeros((len(f), len(rs)), complex)
    kmax = 2.2*kpole(2*np.pi*fmax, h)+5
    k = (np.arange(int(kmax/dk))+.5)*dk
    J = j0(np.outer(k, rs))*(k*dk/2/np.pi)[:, None]
    def one(i):
        w = 2*np.pi*f[i]+1j*EPS
        m = min(len(k), int((2.2*kpole(w.real, h)+5+w.real/CA)/dk)); q = k[:m]
        ga = np.sqrt(q*q-(w/CA)**2); gw = np.sqrt(q*q-(w/CW)**2)
        Z = plate(q, w, h) + RW*G - w*w*RW/gw - w*w*RA/ga
        g = RA*w*w/ga*np.exp(-ga*z)/Z; P[i] = g.real @ J[:m] + 1j*(g.imag @ J[:m])
        x = w*tau                              # half-sine contact, unit impulse
        P[i] *= np.cos(x/2)/(1-(x/np.pi)**2)*np.exp(1j*x/2)
        P[i] *= np.cos(np.pi/2*np.clip((f[i]-.7*fmax)/(.3*fmax), 0, 1))**2
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, np.nonzero((f > 25) & (f < fmax))[0]))
    assert np.isfinite(P).all()           # numpy on Macs prints false matmul warnings
    p = np.fft.irfft(np.conj(P), n, axis=0)*FS
    return p*np.exp(EPS*np.arange(n)/FS)[:, None]

def throw(v=24., up=1.2, h0=.9, e=.80, mu=.06, m=.08):
    """Bounces: (time, distance, impulse)."""
    t = (up+np.sqrt(up*up+2*G*h0))/G; x = v*t; vz = np.sqrt(up*up+2*G*h0); out = []
    while vz > .12:
        J = m*(1+e)*vz; out.append((t, x, J)); v -= mu*(1+e)*vz; vz *= e
        dt = 2*vz/G; t += dt; x += v*dt
    return np.array(out)

def scene(h, B, dist, T):
    p = greens(h, dist, T); n = len(p)
    s = np.zeros(int((B[-1, 0]+T)*FS)+10)
    for i, (t, _, J) in enumerate(B):
        a = int(t*FS); s[a:a+n] += J*p[:, i]
    return s

if __name__ == '__main__':
    for h in (.05, .10, .20, .40): print(f'{h*100:.0f} cm: coincidence {coincidence(h):.0f} Hz')
    B = throw(); print('bounces', len(B)); print(np.round(B, 3))
    parts = []; gap = np.zeros(int(.9*FS))
    norm = lambda s: s/np.abs(s).max()*.8
    taps = greens(.05, [3, 30, 100, 250], 2.0)
    for i in range(4): parts += [norm(taps[:int(1.3*FS), i]), gap*0]
    marks = {}
    def add(name, s): marks[name] = sum(map(len, parts))/FS; parts.extend([norm(s), gap])
    add('thrower, 5 cm', scene(.05, B, B[:, 1], 1.2))
    far = B[-1, 1]+60
    add('other shore, 5 cm', scene(.05, B, far-B[:, 1], 1.6))
    for h in (.10, .20, .40): add(f'thrower, {h*100:.0f} cm', scene(h, B, B[:, 1], 1.2))
    s = np.concatenate(parts); print('length', len(s)/FS, marks, 'far shore at', far)
    np.savez(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'ice.npz'), s=s, taps=taps, B=B)
    with wave.open(OUT+'.wav', 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(FS); o.writeframes((s*32767).astype('<i2').tobytes())
    # checks + picture
    fig, ax = plt.subplots(2, 1, figsize=(13, 9), facecolor='#0b1016')
    i = 3; x = taps[:, i]; r = 250
    def spec(a, y, t0, nf):
        a.specgram(y/np.abs(y).max()+1e-9, NFFT=nf, Fs=FS, noverlap=nf-64, cmap='bone', vmin=-130, vmax=-45, xextent=(t0, t0+len(y)/FS))
        a.set_facecolor('#0b1016'); a.tick_params(colors='#9fb3c0'); a.set_ylabel('Hz', color='#9fb3c0')
    spec(ax[0], x[:int(1.2*FS)], 0, 1024); ax[0].set_ylim(0, 8000)
    ff = np.geomspace(60, 8000, 200); kk = np.array([kpole(2*np.pi*q, .05) for q in ff])
    cg = np.gradient(2*np.pi*ff, kk); ax[0].plot(r/cg, ff, color='#e8a33d', lw=.8, ls='--'); ax[0].set_xlim(0, 1.2)
    ax[0].axvline(r/CA, color='#7cc4e8', lw=.7, ls=':')
    ax[0].set_title('one tap, 250 m away, 5 cm ice   (dashed: arrival time from group speed alone; dotted: sound through air)', color='#cfdbe3', fontsize=10)
    a, b = marks['thrower, 5 cm'], marks['other shore, 5 cm']
    spec(ax[1], s[int(a*FS):int((b+4.5)*FS)], 0, 1024); ax[1].set_ylim(0, 8000)
    ax[1].set_title('the same throw: from where it was thrown, then from the far shore', color='#cfdbe3', fontsize=10)
    plt.tight_layout(); plt.savefig(OUT+'.png', dpi=110, facecolor=fig.get_facecolor())
    for i, r in enumerate((3, 30, 100, 250)):
        y = taps[:, i]; c = int((r/CA+.01)*FS); seg = y[c:c+int(.15*FS)]*np.hanning(int(.15*FS))
        sp = np.abs(np.fft.rfft(seg, 1 << 17)); pre = np.abs(y[:int(r/3500*FS)]).max() if r > 10 else 0
        print(r, 'm: loudest after air arrival', round(np.argmax(sp)*FS/(1 << 17)), 'Hz; before 3500 m/s:', pre/np.abs(y).max(), 'peak at s', np.abs(y).argmax()/FS)
