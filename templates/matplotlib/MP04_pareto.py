import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"], "axes.unicode_minus": False, "font.size": 9, "xtick.direction": "in", "ytick.direction": "in"})
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "preview"
rng = np.random.default_rng(1); cost = np.array([1, 2, 3, 5, 8, 12, 18, 25, 40]); score = np.array([70, 74, 78, 81, 83, 85, 86, 87, 88]) + rng.normal(0, .5, 9)
fig, ax = plt.subplots(figsize=(4.8, 3.3), dpi=200)
ax.scatter(cost, score, s=60, c="#4DBBD5", edgecolor="black", linewidth=.5, label="对比方法")
ax.scatter([6, 10], [87, 89], s=80, c="#E64B35", marker="*", edgecolor="black", linewidth=.5, label="本文方法", zorder=3)
ax.plot(cost[:6], score[:6], "--", color="#555", lw=1, label="示意 Pareto 前沿"); ax.set_xlabel("推理成本（美元 / 千次，示意）"); ax.set_ylabel("得分（示意）")
ax.legend(frameon=False, fontsize=8); ax.spines[["top", "right"]].set_visible(False); ax.set_title("示意数据 · 成本–性能 Pareto", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "MP04_pareto.png"); plt.close(fig)

