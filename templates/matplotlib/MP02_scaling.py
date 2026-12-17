import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"], "axes.unicode_minus": False, "font.size": 9, "xtick.direction": "in", "ytick.direction": "in"})
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "preview"
cols = {"单智能体": "#9E9E9E", "基线A": "#4DBBD5", "本文方法": "#E64B35"}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), dpi=200)
n = np.arange(1, 7)
axes[0].plot(n, np.full_like(n, 72.0, dtype=float), "--", color=cols["单智能体"], label="单智能体基线")
axes[0].plot(n, 73 + 2.2 * np.log1p(n), "-o", color=cols["基线A"], lw=1.5, ms=4, label="基线A")
axes[0].plot(n, 74 + 4.0 * np.log1p(n), "-o", color=cols["本文方法"], lw=1.5, ms=4, label="本文方法")
r = np.arange(1, 5)
axes[1].plot(r, 74 + 1.8 * r, "-o", color=cols["基线A"], lw=1.5, ms=4, label="基线A")
axes[1].plot(r, 75 + 3.2 * r, "-o", color=cols["本文方法"], lw=1.5, ms=4, label="本文方法")
axes[0].set_xlabel("Number of Agents"); axes[0].set_ylabel("准确率 (%)"); axes[0].set_title("准确率 vs. 智能体数量"); axes[0].legend(frameon=False, fontsize=7)
axes[1].set_xlabel("Debate Rounds"); axes[1].set_ylabel("准确率 (%)"); axes[1].set_title("准确率 vs. 辩论轮数"); axes[1].legend(frameon=False, fontsize=7)
for ax in axes: ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("示意数据 · 扩展性曲线", fontsize=8, color="#888"); fig.tight_layout(); fig.savefig(OUT / "MP02_scaling.png"); plt.close(fig)

