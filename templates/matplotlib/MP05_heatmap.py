import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"], "axes.unicode_minus": False, "font.size": 9})
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "preview"
labels = ["方法A", "方法B", "方法C", "方法D", "方法E"]; M = np.array([[1, .4, .2, .1, .0], [.4, 1, .5, .3, .1], [.2, .5, 1, .6, .3], [.1, .3, .6, 1, .5], [.0, .1, .3, .5, 1]])
fig, ax = plt.subplots(figsize=(4.4, 3.6), dpi=200); im = ax.imshow(M, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(5)); ax.set_xticklabels(labels); ax.set_yticks(range(5)); ax.set_yticklabels(labels)
for i in range(5):
    for j in range(5): ax.text(j, i, f"{M[i,j]:.2f}", ha="center", va="center", fontsize=7, color="black")
fig.colorbar(im, ax=ax, fraction=.046, pad=.04, label="相关系数（示意）"); ax.set_title("示意数据 · 相关矩阵热力图", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "MP05_heatmap.png"); plt.close(fig)

