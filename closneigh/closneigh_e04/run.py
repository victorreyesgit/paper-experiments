"""closneigh_e04: radius of probability p in the uniform unit square, three centres.

F_c(r) = area of the disc of centre c and radius r intersected with [0,1]^2 (1D quadrature);
r_c = inverse of F_c by interpolation. Left: linear axes. Right: log-log axes.
Dashed vertical line: level at which the ball of (0.1,0.1) reaches the border.
Reads config.yaml next to this file, writes into out/.
"""
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import yaml
from scipy.integrate import quad

warnings.filterwarnings("ignore")  # harmless roundoff warnings of quad at kinks
HERE = Path(__file__).parent
cfg = yaml.safe_load((HERE / "config.yaml").read_text())
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
ID = cfg["id"]
P = cfg["params"]


def F(r, cx, cy):
    def h(x):
        s = np.sqrt(max(r * r - (x - cx) ** 2, 0.0))
        return max(0.0, min(1.0, cy + s) - max(0.0, cy - s))
    lo, hi = max(0.0, cx - r), min(1.0, cx + r)
    return quad(h, lo, hi, limit=300)[0] if hi > lo else 0.0


plt.rcParams.update({"font.size": 9, "font.family": "serif"})
fig, (axl, axr) = plt.subplots(1, 2, figsize=P["figsize"])
p_lin = np.linspace(*P["p_linear"], 1500)
p_log = np.logspace(np.log10(P["p_log"][0]), np.log10(P["p_log"][1]), 400)
for c, lab, col in zip(P["centres"], P["labels"], P["colors"]):
    rmax = max(np.hypot(c[0] - x, c[1] - y) for x in (0, 1) for y in (0, 1))
    rs = np.linspace(0, rmax, P["n_radii"])
    Fs = np.array([F(r, *c) for r in rs])
    Fs[-1] = 1.0
    axl.plot(p_lin, np.interp(p_lin, Fs, rs), color=col, lw=1.5, label=lab)
    axr.plot(p_log, np.interp(p_log, Fs, rs), color=col, lw=1.5)
for ax in (axl, axr):
    ax.axvline(P["border_level"], color="k", lw=0.5, ls="--")
    ax.grid(True, which="major", lw=0.3, alpha=0.5)
    ax.set(xlabel=r"level $p$", ylabel=r"radius $r_c(p)$")
axl.set(xlim=P["p_linear"], ylim=(0, None))
axl.legend(frameon=False, fontsize=7, loc="upper left")
axr.set(xscale="log", yscale="log")
fig.tight_layout()
fig.savefig(OUT / f"{ID}_radius_level_square.pdf")
fig.savefig(OUT / f"{ID}_radius_level_square.png", dpi=300)
