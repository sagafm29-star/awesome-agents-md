"""make_sound.py <out.wav> : synthesises the 7 s soundtrack (impact at 3.5 s)."""
import numpy as np, wave, sys
R, T, B = 44100, 7.0, 3.5
t = np.arange(int(R*T))/R; g = np.random.default_rng(4); out = np.zeros((len(t), 2))
env = lambda a, b, p=1: np.clip((t-a)/(b-a), 0, 1)**p
def noise(lo, hi):
    F = np.fft.rfft(g.standard_normal(len(t))); f = np.fft.rfftfreq(len(t), 1/R)
    x = np.fft.irfft(F*np.exp(-(np.maximum(0, lo-f)/(lo*.3+1))**2 - (np.maximum(0, f-hi)/(hi*.3))**2), len(t)); return x/np.abs(x).max()
def add(x, pan=0): out[:, 0] += x*(1-pan)/1; out[:, 1] += x*(1+pan)/1
gate = (1-env(3.13, 3.3))                                     # everything is swallowed before the hit
for k, (f0, d) in enumerate(((55, 0), (82.4, .3), (110.4, .6), (164.8, 1.0))):   # drone
    ph = 2*np.pi*np.cumsum(f0*(1+.9*env(1.6, 3.3, 3)))/R; add(.13*env(d, d+1.2)*gate*(np.sin(ph)+.4*np.sin(2*ph+np.sin(3*t))), (k-1.5)*.25)
ph = 2*np.pi*np.cumsum(180*2**(3.6*env(1, 3.3, 2)))/R; add(.10*env(1, 3.3, 2)*gate*np.sin(ph+2.5*np.sin(ph*.5)))   # riser
add(.5*env(.6, 3.25, 3)*gate*noise(700, 7000)*(.75+.25*np.sin(2*np.pi*np.cumsum(4+14*env(1, 3.3, 2))/R)), .1)        # suction
for d, f in ((.05, 220), (.3, 330), (.57, 440)):              # rune ignitions
    u = np.maximum(0, t-d); add((t > d)*.22*np.exp(-u*4)*(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u)), (f-330)/250)
for i in range(15):                                           # lightning ticks
    d = 1.9+i*2.5/30; u = np.maximum(0, t-d); add((t > d)*.16*np.exp(-u*55)*noise(2500, 12000), g.uniform(-.7, .7))
u = np.maximum(0, t-3.36); add((t > 3.36)*(t < B)*.12*np.sin(2*np.pi*2637*u)*(u/.14))   # glint
u = np.maximum(0, t-B); hit = t >= B
ph = 2*np.pi*np.cumsum(hit*(30+130*np.exp(-u*9)))/R; add(hit*1.1*np.exp(-u*1.5)*np.tanh(2.2*np.sin(ph)))              # sub drop
add(hit*1.3*np.exp(-u*7)*noise(60, 9000)); add(hit*.6*np.exp(-u*1.7)*noise(40, 700))
for k, f in enumerate((440, 554.4, 659.3, 880, 1318.5)):      # shimmering pillar chord
    add(hit*.075*np.minimum(1, u*3)*np.exp(-np.maximum(0, u-1.6)*1.5)*np.sin(2*np.pi*f*u+1.2*np.sin(2*np.pi*(5+k)*u)), (k-2)*.35)
for i in range(26):                                           # crystals
    d = B+.07+g.random()*.45 if i < 14 else B+2+g.random(); u2 = np.maximum(0, t-d); f = g.choice((1760, 2217, 2637, 3520, 4435))
    add((t > d)*.05*np.exp(-u2*9)*np.sin(2*np.pi*f*u2), g.uniform(-.9, .9))
wet = out.copy()
for d, a in ((.031, .3), (.047, .25), (.083, .2), (.139, .15), (.21, .1)):
    n = int(d*R); wet[n:] += a*out[:-n, ::-1]*(1 if d < .05 else .8)
wet = np.tanh(wet*.9)*(1-env(6.5, 7))[:, None]; wet *= .92/np.abs(wet).max()
with wave.open(sys.argv[1], "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((wet*32767).astype("<i2").tobytes())
r = lambda a, b: round(float(np.sqrt((wet[int(a*R):int(b*R)]**2).mean())), 3)
print("rms charge", r(2, 3), "silence", r(3.31, 3.36), "impact", r(3.5, 3.8), "tail", r(6.3, 6.9))
