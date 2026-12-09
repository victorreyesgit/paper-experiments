"""closneigh_e03: radius of probability p at the pole of a normalised geodesic cap of S^d.

F_0(r) = int_0^r sin^{d-1}(theta u) du / int_0^1 sin^{d-1}(theta u) du, 0 <= r <= 1
(theta = 0: flat unit d-ball, F_0(r) = r^d). r_0 = inverse of F_0 by interpolation.
Left: linear axes. Right: log-log axes.
Reads config.yaml next to this file, writes into out/.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import yaml
from scipy.integrate import cumulative_trapezoid

HERE = Path(__file__).parent
cfg = yaml.safe_load((HERE / "config.yaml").read_text())
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
ID = cfg["id"]
P = cfg["params"]


def r0(p, theta, d, n):
    u = np.linspace(0, 1, n)
    g = u ** (d - 1) if theta == 0 else np.sin(theta * u) ** (d - 1)
    F = cumulative_trapezoid(g, u, initial=0)
    F /= F[-1]
    return np.interp(p, F, u)


plt.rcParams.update({"font.size": 9, "font.family": "serif"})
fig, (axl, axr) = plt.subplots(1, 2, figsize=P["figsize"])
p_lin = np.linspace(*P["p_linear"], 1500)
p_log = np.logspace(np.log10(P["p_log"][0]), np.log10(P["p_log"][1]), 400)
for th, lab, col in zip(P["thetas"], P["labels"], P["colors"]):
    axl.plot(p_lin, r0(p_lin, th, P["d"], P["grid_points"]), color=col, lw=1.4, label=lab)
    axr.plot(p_log, r0(p_log, th, P["d"], P["grid_points"]), color=col, lw=1.4)
axl.set(xlim=P["p_linear"], ylim=(0, 1.02), xlabel=r"level $p$", ylabel=r"radius $r_0(p)$")
axl.legend(frameon=False, fontsize=7, loc="lower right")
axr.set(xscale="log", yscale="log", xlabel=r"level $p$", ylabel=r"radius $r_0(p)$")
for ax in (axl, axr):
    ax.grid(True, which="major", lw=0.3, alpha=0.5)
fig.tight_layout()
fig.savefig(OUT / f"{ID}_radius_level_cap.pdf")
fig.savefig(OUT / f"{ID}_radius_level_cap.png", dpi=300)
