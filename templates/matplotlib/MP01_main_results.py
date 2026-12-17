import os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"], "axes.unicode_minus": False, "font.size": 9, "xtick.direction": "in", "ytick.direction": "in"})
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "preview"
rng = np.random.default_rng(0); methods = ["单智能体", "基线A", "基线B", "本文方法"]; benches = ["基准1", "基准2", "基准3", "基准4"]
base = [72.0, 75.5, 70.2, 68.0]; gain = [0.0, 3.0, 4.5, 9.5]
fig, ax = plt.subplots(figsize=(6.4, 3.2), dpi=200); width = 0.18
cols = ["#9E9E9E", "#4DBBD5", "#3C5488", "#E64B35"]
for i, m in enumerate(methods):
    vals = [b + gain[i] + rng.normal(0, .4) for b in base]; x = np.arange(len(benches)) + (i - 1.5) * width
    ax.bar(x, vals, width, label=m, color=cols[i], edgecolor="black", linewidth=.5)
ax.set_xticks(np.arange(len(benches))); ax.set_xticklabels(benches); ax.set_ylabel("准确率 (%)"); ax.set_ylim(60, 90)
ax.legend(ncol=4, frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(.5, 1.13)); ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("示意数据 · 主结果分组柱状图", y=.99, fontsize=8, color="#888"); fig.tight_layout(); fig.savefig(OUT / "MP01_main_results.png"); plt.close(fig)

