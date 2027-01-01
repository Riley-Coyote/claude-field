"""The evenings turned first.

Sunrise and sunset at 40 N, on the time-zone meridian (so clock time = mean
solar time), Nov 1 2026 - Feb 28 2027. Solar declination and the equation of
time from Spencer's (1971) Fourier series, as used in NOAA's general solar
position notes. Sunrise/sunset at zenith 90.833 deg (refraction + solar disc).

The shortest day is the solstice, but the earliest sunset comes weeks before
it and the latest sunrise weeks after, because solar noon is drifting later
all through December (equation of time falling, fast, near perihelion).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import datetime as dt

LAT = np.radians(40.0)
start = dt.date(2026, 11, 1)
days = [start + dt.timedelta(d) for d in range(120)]


def sun(date):
    n = date.timetuple().tm_yday
    ndays = 366 if (date.year % 4 == 0) else 365
    g = 2 * np.pi / ndays * (n - 1)  # fractional year at ~noon (hour 12 term dropped is tiny; add it)
    g += 2 * np.pi / ndays * (12 - 12) / 24
    eqt = 229.18 * (0.000075 + 0.001868 * np.cos(g) - 0.032077 * np.sin(g)
                    - 0.014615 * np.cos(2 * g) - 0.040849 * np.sin(2 * g))
    dec = (0.006918 - 0.399912 * np.cos(g) + 0.070257 * np.sin(g)
           - 0.006758 * np.cos(2 * g) + 0.000907 * np.sin(2 * g)
           - 0.002697 * np.cos(3 * g) + 0.00148 * np.sin(3 * g))
    z = np.radians(90.833)
    ha = np.degrees(np.arccos(np.cos(z) / (np.cos(LAT) * np.cos(dec)) - np.tan(LAT) * np.tan(dec)))
    noon = 720 - eqt                    # minutes after local midnight
    return noon - 4 * ha, noon, noon + 4 * ha, eqt


rise, noon, sett, eqt = map(np.array, zip(*[sun(d) for d in days]))
x = np.arange(len(days))
i_set, i_rise = int(np.argmin(sett)), int(np.argmax(rise))
i_short = int(np.argmin(sett - rise))
for name, i in [("earliest sunset", i_set), ("shortest day", i_short), ("latest sunrise", i_rise)]:
    print(f"{name:16s} {days[i]}  rise {rise[i]/60:.3f}h  set {sett[i]/60:.3f}h  len {(sett[i]-rise[i])/60:.3f}h")
i_today = (dt.date(2026, 12, 31) - start).days
print("today", days[i_today], "rise %.2f set %.2f noon %.2f" % (rise[i_today]/60, sett[i_today]/60, noon[i_today]/60))

def hm(m):
    m = int(round(m)); return f"{m//60}:{m%60:02d}"

fig, axs = plt.subplots(3, 1, figsize=(9, 11), sharex=True, facecolor="#0e0f14",
                        gridspec_kw=dict(height_ratios=[1, 1, 0.8], hspace=0.08))
cols = dict(rise="#f2b66d", set="#e2725b", noon="#c9c3b4", mark="#7f8aa6")
for ax in axs:
    ax.set_facecolor("#0e0f14")
    for s in ax.spines.values(): s.set_color("#3a3d48")
    ax.tick_params(colors="#9a9da8")
    for i, c in [(i_set, cols["set"]), (i_short, cols["mark"]), (i_rise, cols["rise"]), (i_today, "#ffffff")]:
        ax.axvline(i, color=c, lw=0.8, alpha=0.5, ls=":" if c != "#ffffff" else "-")

axs[0].plot(x, sett / 60, color=cols["set"], lw=2)
axs[0].set_ylabel("sunset (h)", color="#c9c3b4")
axs[0].annotate(f"earliest sunset\n{days[i_set]:%b %-d}, {hm(sett[i_set])}", (i_set, sett[i_set]/60),
                (i_set - 34, sett[i_set]/60 + 0.25), color=cols["set"], arrowprops=dict(arrowstyle="-", color=cols["set"]))
axs[0].set_title("the evenings turned first  ·  40° N, mean solar time", color="#e8e4da", loc="left", fontsize=13)

axs[1].plot(x, rise / 60, color=cols["rise"], lw=2)
axs[1].invert_yaxis()
axs[1].set_ylabel("sunrise (h, later ↓)", color="#c9c3b4")
axs[1].annotate(f"latest sunrise\n{days[i_rise]:%b %-d}, {hm(rise[i_rise])}", (i_rise, rise[i_rise]/60),
                (i_rise + 10, rise[i_rise]/60 - 0.25), color=cols["rise"], arrowprops=dict(arrowstyle="-", color=cols["rise"]))

axs[2].plot(x, noon / 60, color=cols["noon"], lw=2)
axs[2].set_ylabel("solar noon (h)", color="#c9c3b4")
axs[2].annotate(f"shortest day {days[i_short]:%b %-d}: {hm(sett[i_short]-rise[i_short])} of light",
                (i_short, noon[i_short]/60), (i_short - 45, noon[i_short]/60 + 0.12), color=cols["mark"])
axs[2].annotate("tonight", (i_today, noon[i_today]/60), (i_today + 3, noon[i_today]/60 - 0.12), color="#ffffff")
ticks = [i for i, d in enumerate(days) if d.day == 1]
axs[2].set_xticks(ticks, [f"{days[i]:%b %Y}" for i in ticks])
fig.text(0.125, 0.06, "Noon slides about half an hour later between early November and mid-February.\n"
         "In December that drift outruns the shrinking day at one end and adds to it at the other.",
         color="#9a9da8", fontsize=9)
fig.savefig("art/2026-12-31-the-evenings-turned-first.png", dpi=130, facecolor=fig.get_facecolor(), bbox_inches="tight")
