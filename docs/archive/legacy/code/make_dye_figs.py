# -*- coding: utf-8 -*-
"""
Build dye-camera figures for slide 5.

Outputs (to midterm/figures/):
  fig_dye_real.png         - full real frame with the ROI box marked
  fig_dye_roi_compare.png  - same ROI crop for N randomly sampled frames (3x3)

ROI source: unarchived/roi.json (from roi_picker.py). If missing, defaults to
cell 5 of a 3x3 grid on the reference frame.

Run:
    python unarchived/make_dye_figs.py
"""
import argparse
import glob
import json
import os
import random
import re

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.image import imread

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

DEFAULT_DIR = r"D:\Code\Graduation\DATA\data\group2_white\g1"
DEFAULT_PICS = os.path.join(DEFAULT_DIR, "pics")
DEFAULT_OUT = r"D:\Code\Graduation\midterm\figures"
DEFAULT_ROI = r"D:\Code\Graduation\unarchived\roi.json"


def load_roi(path, img_w, img_h, grid=3):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            d = json.load(f)
        r = d["roi"]
        return int(r["x"]), int(r["y"]), int(r["w"]), int(r["h"])
    cw, ch = img_w // grid, img_h // grid
    j, i = 1, 1  # center cell (cell 5)
    return j * cw, i * ch, cw, ch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pics", default=DEFAULT_PICS)
    ap.add_argument("--roi", default=DEFAULT_ROI)
    ap.add_argument("--outdir", default=DEFAULT_OUT)
    ap.add_argument("--ref", type=int, default=500)
    ap.add_argument("--n", type=int, default=9, help="number of random frames")
    ap.add_argument("--seed", type=int, default=0, help="random seed (reproducible)")
    ap.add_argument("--frames", default="", help="explicit frame numbers, e.g. 1,100,500,900")
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    def path(n):
        return os.path.join(args.pics, f"frame_{n}.jpg")

    ref = imread(path(args.ref))
    h, w = ref.shape[:2]
    x, y, rw, rh = load_roi(args.roi, w, h)
    print(f"image {w}x{h}, ROI x={x} y={y} w={rw} h={rh}")

    # ---- fig_dye_real: full frame + ROI box ----
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.imshow(ref)
    ax.add_patch(Rectangle((x, y), rw, rh, fill=False, edgecolor="#E53935", lw=2.4))
    ax.text(x + 10, y - 12, "ROI", color="#E53935", fontsize=12, fontweight="bold")
    ax.set_title("有机染料调制灰度相机实拍（滤光点阵列）", fontsize=13, fontweight="bold")
    ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    p_real = os.path.join(args.outdir, "fig_dye_real.png")
    fig.savefig(p_real, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("[OK]", p_real)

    # ---- pick frames: explicit or random N ----
    if args.frames.strip():
        frames = [int(t) for t in args.frames.split(",")]
    else:
        avail = []
        for f in glob.glob(os.path.join(args.pics, "frame_*.jpg")):
            m = re.search(r"frame_(\d+)\.jpg$", os.path.basename(f))
            if m:
                avail.append(int(m.group(1)))
        avail.sort()
        rng = random.Random(args.seed)
        frames = sorted(rng.sample(avail, min(args.n, len(avail))))
    print("frames:", frames)

    n = len(frames)
    ncol = int(np.ceil(np.sqrt(n)))
    nrow = int(np.ceil(n / ncol))

    # ---- fig_dye_roi_compare: same ROI across frames (grid) ----
    fig, axes = plt.subplots(nrow, ncol, figsize=(3.0 * ncol, 2.1 * nrow))
    axes = np.atleast_1d(axes).ravel()
    for k, fn in enumerate(frames):
        ax = axes[k]
        im = imread(path(fn))
        crop = im[y:y + rh, x:x + rw]
        gray = (crop[..., :3] @ np.array([0.299, 0.587, 0.114])) if crop.ndim == 3 else crop
        ax.imshow(crop)
        ax.set_title(f"frame_{fn}  灰度均值={gray.mean():.0f}", fontsize=9.5)
        ax.set_xticks([]); ax.set_yticks([])
    for k in range(n, len(axes)):
        axes[k].axis("off")
    fig.suptitle("同一滤光点区域在不同光照射下的响应对比", fontsize=13, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    p_cmp = os.path.join(args.outdir, "fig_dye_roi_compare.png")
    fig.savefig(p_cmp, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("[OK]", p_cmp)


if __name__ == "__main__":
    main()
