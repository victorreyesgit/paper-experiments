"""Run one experiment: reads config.yaml next to this file, writes into out/."""
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).parent
cfg = yaml.safe_load((HERE / "config.yaml").read_text())
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(cfg["seed"])
ID = cfg["id"]

# --- experiment ---

# --- outputs: every file name starts with ID ---
# fig.savefig(OUT / f"{ID}_<name>.pdf"); fig.savefig(OUT / f"{ID}_<name>.png", dpi=300)
