"""closneigh_e02: radius of probability p at the centre of the uniform unit D-ball.

Exact curves r_0(p) = p^(1/D). Left: linear axes. Right: log-log axes (slope 1/D).
Reads config.yaml next to this file, writes into out/.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import yaml

HERE = Path(__file__).parent
cfg = yaml.safe_load((HERE / "config.yaml").read_text())
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
ID = cfg["id"]
P = cfg["params"]

plt.rcParams.update({"font.size": 9, "font.family": "serif"})
cols = plt.cm.viridis(np.linspace(0, 0.85, len(P["dims"])))
fig, (axl, axr) = plt.subplots(1, 2, figsize=P["figsize"])
p_lin = np.linspace(*P["p_linear"], 1500)
p_log = np.logspace(np.log10(P["p_log"][0]), np.log10(P["p_log"][1]), 400)
for D, col in zip(P["dims"], cols):
    axl.plot(p_lin, p_lin ** (1 / D), color=col, lw=1.5, label=rf"$D={D}$")
    axr.plot(p_log, p_log ** (1 / D), color=col, lw=1.5)
axl.set(xlim=P["p_linear"], ylim=(0, 1.02), xlabel=r"level $p$", ylabel=r"radius $r_0(p)$")
axl.legend(frameon=False, fontsize=7, loc="lower right")
axr.set(xscale="log", yscale="log", xlabel=r"level $p$", ylabel=r"radius $r_0(p)$")
for ax in (axl, axr):
    ax.grid(True, which="major", lw=0.3, alpha=0.5)
fig.tight_layout()
fig.savefig(OUT / f"{ID}_radius_level_ball.pdf")
fig.savefig(OUT / f"{ID}_radius_level_ball.png", dpi=300)
