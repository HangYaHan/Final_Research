# -*- coding: utf-8 -*-
"""
ROI picker (matplotlib version, no OpenCV needed).

Draws a 3x3 grid over a reference frame; click a cell to pick it as the ROI.
Saves the ROI pixel box to roi.json.

Run:
    python unarchived/roi_picker.py
Options:
    --image  reference frame (default group2_white/g1/pics/frame_500.jpg)
    --out    output json (default unarchived/roi.json)

Keys / mouse:  left-click = pick cell | r = reset | s = save & quit | q = quit
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.image import imread

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

DEF_IMG = r"D:\Code\Graduation\DATA\data\group2_white\g1\pics\frame_500.jpg"
DEF_OUT = r"D:\Code\Graduation\unarchived\roi.json"
GRID = 3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", default=DEF_IMG)
    ap.add_argument("--out", default=DEF_OUT)
    ap.add_argument("--grid", type=int, default=GRID)
    args = ap.parse_args()

    img = imread(args.image)
    h, w = img.shape[:2]
    g = args.grid
    cw, ch = w // g, h // g
    state = {"cell": None, "rect": None}

    fig, ax = plt.subplots(figsize=(12, 6.75))
    ax.imshow(img)
    ax.set_xticks([]); ax.set_yticks([])
    for i in range(g):
        for j in range(g):
            x0, y0 = j * cw, i * ch
            ax.add_patch(Rectangle((x0, y0), cw, ch, fill=False, edgecolor="#808080", lw=1))
            ax.text(x0 + 8, y0 + 26, str(i * g + j + 1), color="#808080", fontsize=15)
    ax.set_title("3x3 网格选区：点击某个格子作为 ROI（s 保存，r 重置，q 退出）", fontsize=12)

    def onclick(event):
        if event.inaxes != ax or event.xdata is None:
            return
        j = min(int(event.xdata // cw), g - 1)
        i = min(int(event.ydata // ch), g - 1)
        x0, y0 = j * cw, i * ch
        state["cell"] = i * g + j + 1
        if state["rect"] is not None:
            state["rect"].remove()
        state["rect"] = Rectangle((x0, y0), cw, ch, fill=False, edgecolor="#E53935", lw=3)
        ax.add_patch(state["rect"])
        fig.canvas.draw_idle()

    def onkey(event):
        if event.key == "r":
            if state["rect"] is not None:
                state["rect"].remove()
                state["rect"] = None
            state["cell"] = None
            fig.canvas.draw_idle()
        elif event.key == "s":
            if state["cell"] is None:
                print("no cell selected")
                return
            j = (state["cell"] - 1) % g
            i = (state["cell"] - 1) // g
            data = {
                "ref_image": os.path.basename(args.image),
                "grid": g,
                "cell": state["cell"],
                "img_wh": [w, h],
                "roi": {"x": j * cw, "y": i * ch, "w": cw, "h": ch},
            }
            with open(args.out, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("saved", args.out, data["roi"])
            plt.close(fig)
        elif event.key == "q":
            print("quit (no save)")
            plt.close(fig)

    fig.canvas.mpl_connect("button_press_event", onclick)
    fig.canvas.mpl_connect("key_press_event", onkey)
    plt.show()


if __name__ == "__main__":
    main()
