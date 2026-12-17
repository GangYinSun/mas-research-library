import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"], "axes.unicode_minus": False, "font.size": 9, "xtick.direction": "in", "ytick.direction": "in"})
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "preview"
variants = ["完整系统", "w/o 模块A", "w/o 模块B", "w/o 记忆"]; first = np.array([65, 52, 58, 50]); retry = np.array([15, 10, 12, 14])
x = np.arange(len(variants)); fig, ax = plt.subplots(figsize=(5.4, 3.0), dpi=200)
ax.bar(x, first, .55, label="一次通过", color="#3C5488", edgecolor="black", linewidth=.5)
ax.bar(x, retry, .55, bottom=first, label="重试后通过", color="#9ED6E0", edgecolor="black", linewidth=.5)
for i in range(len(x)): ax.text(i, first[i] + retry[i] + .8, f"{first[i]+retry[i]}%", ha="center", fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(variants); ax.set_ylabel("成功率 (%)"); ax.set_ylim(0, 95); ax.legend(frameon=False, fontsize=8); ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("示意数据 · 消融堆叠柱状图", fontsize=8, color="#888"); fig.tight_layout(); fig.savefig(OUT / "MP03_ablation.png"); plt.close(fig)

