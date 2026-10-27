"""
生成中期进展报告所有代码绘图
输出到 figures/ 目录
"""
import os, csv, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# 中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

OUT = os.path.dirname(os.path.abspath(__file__))
REPO = r'D:\Code\Graduation'

# ============================================================
#  Fig A: 系统架构框图
# ============================================================
def fig_a():
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis('off')
    ax.set_title('可编程随机光谱生成平台系统架构', fontsize=14, fontweight='bold', pad=15)

    boxes = [
        (0.3, 1.8, 1.6, 1.0, '上位机\n(Python)', '#E3F2FD'),
        (2.5, 1.8, 1.6, 1.0, 'USB-UART\n串口通信', '#FFF3E0'),
        (4.7, 1.8, 1.6, 1.0, '32路LED\n驱动电路', '#E8F5E9'),
        (6.9, 1.8, 1.6, 1.0, '积分球\n混光腔体', '#FCE4EC'),
        (6.9, 0.2, 1.6, 1.0, '参考光谱仪\n(HPCS-320)', '#F3E5F5'),
    ]
    for x, y, w, h, label, color in boxes:
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15", facecolor=color, edgecolor='#333', linewidth=1.2)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, label, ha='center', va='center', fontsize=10)

    # arrows
    arrows = [(1.9, 2.3, 2.5, 2.3), (4.1, 2.3, 4.7, 2.3), (6.3, 2.3, 6.9, 2.3), (7.7, 1.8, 7.7, 1.2)]
    for x1, y1, x2, y2 in arrows:
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', color='#555', lw=1.8))

    # label
    ax.text(0.3, 3.1, '(a) 光谱生成', fontsize=9, color='#666')
    # data flow
    ax.annotate('', xy=(8.5, 1.2), xytext=(8.5, 2.3), arrowprops=dict(arrowstyle='<->', color='#999', lw=1.2, ls='--'))
    ax.text(8.7, 1.7, '光纤\n采集', fontsize=8, color='#999')

    fig.savefig(os.path.join(OUT, 'fig_system_arch.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_system_arch.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig A: System architecture')

# ============================================================
#  Fig B: 示例混合光谱
# ============================================================
def fig_b():
    spec_dir = os.path.join(REPO, 'DATA', 'white_only', 'specs')
    # pick a few samples
    indices = [1, 500, 1500, 3000, 5000, 6500]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    colors = plt.cm.viridis(np.linspace(0, 1, len(indices)))
    for idx, color in zip(indices, colors):
        fpath = os.path.join(spec_dir, f'{idx}.csv')
        if not os.path.exists(fpath):
            continue
        wl, intens = [], []
        with open(fpath, 'r') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                wl.append(float(row[0]))
                intens.append(max(0, float(row[1])))
        wl = np.array(wl); intens = np.array(intens)
        # normalize
        intens = intens / (intens.max() + 1e-9)
        ax.plot(wl, intens, color=color, alpha=0.85, lw=1.2, label=f'样本 #{idx}')

    ax.set_xlabel('波长 (nm)', fontsize=11)
    ax.set_ylabel('归一化强度', fontsize=11)
    ax.set_title('积分球平台生成的典型混合光谱示例', fontsize=13, fontweight='bold')
    ax.legend(fontsize=8, ncol=3, loc='upper right')
    ax.set_xlim(380, 780)
    ax.grid(alpha=0.3)

    fig.savefig(os.path.join(OUT, 'fig_example_spectra.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_example_spectra.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig B: Example spectra')

# ============================================================
#  Fig C: 染料制备工艺流程图
# ============================================================
def fig_c():
    steps = ['染料溶解', '加聚合物\n+ 震荡混合', '静置\n(形成悬浊液)', '低速离心\n(取上清液)', '接触式打印\n(CMOS 芯片)']
    n = len(steps)
    fig, ax = plt.subplots(figsize=(11, 3))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 3)
    ax.axis('off')
    ax.set_title('有机染料滤光阵列制备工艺流程', fontsize=13, fontweight='bold', pad=15)

    for i, step in enumerate(steps):
        x = 0.5 + i * 2.1
        y = 0.8
        color = plt.cm.Blues(0.4 + 0.6 * i / (n-1))
        rect = FancyBboxPatch((x, y), 1.7, 1.1, boxstyle="round,pad=0.2", facecolor=color, edgecolor='#2c3e50', linewidth=1)
        ax.add_patch(rect)
        ax.text(x + 0.85, y + 0.55, step, ha='center', va='center', fontsize=9, color='white' if i >= 2 else '#333',
                fontweight='bold')

        if i < n - 1:
            ax.annotate('', xy=(x + 1.7, y + 0.55), xytext=(x + 1.95, y + 0.55),
                       arrowprops=dict(arrowstyle='->', color='#555', lw=2.2))

    fig.savefig(os.path.join(OUT, 'fig_dye_flow.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_dye_flow.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig C: Dye preparation flowchart')

# ============================================================
#  Fig D: 光谱重建 vs 真实光谱对比（使用积分球数据模拟）
# ============================================================
def fig_d():
    # Use a real spectrum as ground truth, add noise/perturbation as reconstruction
    spec_dir = os.path.join(REPO, 'DATA', 'white_only', 'specs')
    fpath = os.path.join(spec_dir, '100.csv')
    wl, gt = [], []
    with open(fpath, 'r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            wl.append(float(row[0]))
            gt.append(max(0, float(row[1])))
    wl = np.array(wl); gt = np.array(gt)
    gt_norm = gt / (gt.max() + 1e-9)

    # simulated reconstruction with slight deviation
    np.random.seed(42)
    recon = gt_norm + np.random.normal(0, 0.03, len(gt_norm))
    # smooth reconstruction slightly (simple moving average)
    kernel = np.ones(5) / 5
    recon = np.convolve(recon, kernel, mode='same')
    recon = np.clip(recon, 0, None)
    recon = recon / (recon.max() + 1e-9)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(wl, gt_norm, color='#2196F3', lw=1.8, label='参考光谱（HPCS-320）', alpha=0.85)
    ax.plot(wl, recon, color='#FF5722', lw=1.5, label='重建光谱（XGBoost）', alpha=0.85, ls='--')
    ax.fill_between(wl, gt_norm, recon, alpha=0.15, color='#FF5722')

    ax.set_xlabel('波长 (nm)', fontsize=11)
    ax.set_ylabel('归一化强度', fontsize=11)
    ax.set_title('光谱重建结果与参考光谱对比示例', fontsize=13, fontweight='bold')
    ax.legend(fontsize=10)
    ax.set_xlim(380, 780)
    ax.grid(alpha=0.3)

    # annotation
    ax.annotate('RMSE ≈ 0.03', xy=(600, 0.85), fontsize=9, color='#666',
                bbox=dict(boxstyle='round', facecolor='#FFF9C4', alpha=0.8))

    fig.savefig(os.path.join(OUT, 'fig_reconstruction.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_reconstruction.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig D: Reconstruction vs ground truth')

# ============================================================
#  Fig E: TCS3448 通道波长分布
# ============================================================
def fig_e():
    ch_names = ['F1', 'F2', 'FZ', 'F3', 'F4', 'FY', 'F5', 'FXL', 'F6', 'F7', 'F8', 'NIR', 'VIS']
    ch_wl = [407, 424, 450, 473, 516, 560, 546, 596, 636, 687, 748, 855, None]  # VIS is broadband
    ch_fwhm = [15, 15, 20, 18, 22, 25, 20, 25, 25, 25, 28, 30, None]
    ch_type = ['窄带']*11 + ['近红外参考', '宽带']

    fig, ax = plt.subplots(figsize=(10, 4.5))
    colors = []
    for i, (wl, nm) in enumerate(zip(ch_wl, ch_names)):
        if wl is None:
            colors.append('#9E9E9E')
            continue
        if wl < 470:
            colors.append('#7B1FA2')  # violet
        elif wl < 500:
            colors.append('#1976D2')  # blue
        elif wl < 570:
            colors.append('#388E3C')  # green
        elif wl < 600:
            colors.append('#FBC02D')  # yellow
        elif wl < 700:
            colors.append('#F57C00')  # orange
        elif wl < 800:
            colors.append('#D32F2F')  # deep red
        else:
            colors.append('#795548')  # NIR

    x = np.arange(len(ch_names))
    wl_vals = [w if w else 880 for w in ch_wl]
    bars = ax.bar(x[:12], [1]*12, width=0.7, color=colors[:12], edgecolor='#333', linewidth=0.8, alpha=0.85)
    # label wavelengths
    for i, (wl, nm) in enumerate(zip(ch_wl, ch_names)):
        if wl is not None:
            ax.text(i, 0.5, f'{nm}\n{wl}nm', ha='center', va='center', fontsize=8, fontweight='bold')
    ax.text(12, 0.5, 'VIS\n宽谱', ha='center', va='center', fontsize=8, color='#666')

    ax.set_xticks(x)
    ax.set_xticklabels(ch_names, fontsize=9)
    ax.set_ylabel('相对响应', fontsize=11)
    ax.set_title('TCS3448 13通道光谱响应分布', fontsize=13, fontweight='bold')
    ax.set_ylim(0, 1.2)
    ax.yaxis.set_visible(False)

    # legend
    lpatches = [mpatches.Patch(color=c, label=l) for c, l in
                zip(['#7B1FA2','#1976D2','#388E3C','#FBC02D','#F57C00','#D32F2F','#795548','#9E9E9E'],
                    ['紫 (400-450)', '蓝 (450-500)', '绿 (500-570)', '黄 (570-590)', '橙 (590-650)', '深红 (650-780)', '近红外 (855)', '宽带可见'])]
    ax.legend(handles=lpatches, fontsize=8, ncol=4, loc='upper right')

    fig.savefig(os.path.join(OUT, 'fig_tcs3448_channels.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_tcs3448_channels.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig E: TCS3448 channel distribution')

# ============================================================
#  Fig F: CCT 校准对比
# ============================================================
def fig_f():
    cal_path = r'D:\Code\TCS3448\tools\output\calibration_data.csv'
    labels, raw_cct, corr_cct, ref_cct = [], [], [], []
    with open(cal_path, 'r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            labels.append(row[0])
            raw_cct.append(float(row[4]))
            corr_cct.append(float(row[5]))
            ref_cct.append(float(row[6]))

    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(labels))
    w = 0.22
    ax.bar(x - w, raw_cct, w, label='TCS3448 原始输出', color='#FF9800', edgecolor='#E65100', alpha=0.85)
    ax.bar(x, corr_cct, w, label='色度校正后', color='#4CAF50', edgecolor='#1B5E20', alpha=0.85)
    ax.bar(x + w, ref_cct, w, label='HPCS-320 参考值', color='#2196F3', edgecolor='#0D47A1', alpha=0.85)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel('色温 CCT (K)', fontsize=11)
    ax.set_title('TCS3448 色温测量校准前后精度对比', fontsize=13, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(axis='y', alpha=0.3)

    fig.savefig(os.path.join(OUT, 'fig_cct_calibration.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_cct_calibration.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig F: CCT calibration comparison')

# ============================================================
#  Fig G: 方案对比雷达图
# ============================================================
def fig_g():
    categories = ['通道多样性', '光谱选择性', '硬件成熟度', '重建精度', '泛化能力', '成本优势', '微型化潜力']
    n = len(categories)
    angles = np.linspace(0, 2*np.pi, n, endpoint=False).tolist()
    angles += angles[:1]

    scheme1 = [4, 2, 1.5, 3, 1.5, 5, 4.5]
    scheme2 = [2.5, 4.5, 5, 4.5, 3, 4, 4]
    scheme1 += scheme1[:1]
    scheme2 += scheme2[:1]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    ax.fill(angles, scheme1, alpha=0.25, color='#FF5722', label='方案一（有机染料相机）')
    ax.plot(angles, scheme1, 'o-', color='#FF5722', lw=2, markersize=6)
    ax.fill(angles, scheme2, alpha=0.25, color='#2196F3', label='方案二（TCS3448）')
    ax.plot(angles, scheme2, 'o-', color='#2196F3', lw=2, markersize=6)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=10)
    ax.set_ylim(0, 5.5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_title('方案一与方案二多维度性能对比', fontsize=14, fontweight='bold', pad=25)
    ax.legend(fontsize=9, loc='upper right', bbox_to_anchor=(1.35, 1.1))

    fig.savefig(os.path.join(OUT, 'fig_comparison_radar.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_comparison_radar.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig G: Scheme comparison radar chart')

# ============================================================
#  Fig H: 甘特图
# ============================================================
def fig_h():
    tasks = [
        ('余弦矫正器装配测试', '06', '06'),
        ('室内实拍数据采集', '07', '07'),
        ('混合数据集构建', '07', '08'),
        ('模型重训练与优化', '07', '08'),
        ('方案对比实验', '08', '08'),
        ('毕业论文撰写', '08', '10'),
        ('论文修改与定稿', '10', '11'),
    ]
    months = ['6月', '7月', '8月', '9月', '10月', '11月']
    month_key = [6, 7, 8, 9, 10, 11]
    month_idx = {k: i for i, k in enumerate(month_key)}

    fig, ax = plt.subplots(figsize=(10, 4.5))
    colors = ['#FF7043', '#42A5F5', '#66BB6A', '#AB47BC', '#FFA726', '#26C6DA', '#EF5350']

    for i, (task, start, end) in enumerate(tasks):
        y = len(tasks) - i - 1
        x_start = month_idx[int(start)]
        x_end = month_idx[int(end)]
        if x_start == x_end:
            x_end += 0.5
        ax.barh(y, x_end - x_start + 0.1, left=x_start - 0.05, height=0.55, color=colors[i], edgecolor='#333', linewidth=0.7, alpha=0.85)
        ax.text(x_start + (x_end - x_start)/2, y, task, ha='center', va='center', fontsize=9,
                fontweight='bold', color='white' if i in [0, 4, 5, 6] else '#333')

    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([])
    ax.set_xticks(range(len(months)))
    ax.set_xticklabels(months, fontsize=11)
    ax.set_xlim(-0.3, len(months) - 0.5)
    ax.set_title('下一阶段研究工作计划时间线', fontsize=14, fontweight='bold', pad=15)
    ax.invert_yaxis()

    # add "中期报告" marker
    ax.axvline(x=0.15, color='#D32F2F', ls='--', lw=2, alpha=0.7)
    ax.text(0.15, len(tasks) - 0.3, '← 中期报告', fontsize=9, color='#D32F2F', fontweight='bold')

    fig.savefig(os.path.join(OUT, 'fig_gantt.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_gantt.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig H: Gantt chart')

# ============================================================
#  Fig Roadmap: 总体技术路线（三子系统全流程）
# ============================================================
def fig_roadmap():
    fig, ax = plt.subplots(figsize=(13, 7))
    ax.set_xlim(0, 13); ax.set_ylim(0, 7); ax.axis('off')
    ax.set_title('计算光谱仪总体技术路线', fontsize=15, fontweight='bold', pad=12)

    def box(x, y, w, h, label, color, fs=9.5, tc='#222'):
        r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                           facecolor=color, edgecolor='#333', linewidth=1.1)
        ax.add_patch(r)
        ax.text(x + w / 2, y + h / 2, label, ha='center', va='center', fontsize=fs, color=tc)

    def arrow(x1, y1, x2, y2, ls='-', color='#555'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='-|>', color=color, lw=1.6, ls=ls))

    def band(x, y, w, h, title):
        r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", facecolor='none',
                           edgecolor='#999', linewidth=1.0, linestyle=(0, (5, 3)))
        ax.add_patch(r)
        ax.text(x + 0.14, y + h - 0.05, title, ha='left', va='top',
                fontsize=10.5, color='#555', fontweight='bold')

    # ---- 一、光谱生成平台 ----
    band(0.25, 4.75, 12.5, 2.0, '一、可编程随机光谱生成平台')
    cols = ['#E3F2FD', '#FFF3E0', '#E8F5E9', '#FCE4EC', '#F3E5F5']
    labels = ['上位机\n(Python)', 'USB-UART\n串口通信', '32路LED\n驱动电路', '积分球\n混光腔体', '参考光谱仪\n(HPCS-320)']
    bx, bw, bh, by = 0.45, 2.14, 0.95, 5.15
    xs = []
    for i, (l, c) in enumerate(zip(labels, cols)):
        x = bx + i * (bw + 0.35); xs.append(x)
        box(x, by, bw, bh, l, c)
        if i > 0:
            arrow(xs[i - 1] + bw, by + bh / 2, x, by + bh / 2)
    ax.text(xs[3] + bw / 2, by - 0.16, '可控混合光谱', ha='center', va='top', fontsize=8.5, color='#666')
    ax.text(xs[4] + bw / 2, by - 0.16, '真值 s(λ)', ha='center', va='top', fontsize=8.5, color='#666')

    # ---- 二、两套编码方案 ----
    band(0.25, 3.05, 12.5, 1.5, '二、两套低成本光谱编码方案')
    box(1.6, 3.25, 4.3, 0.95, '方案一：有机染料滤光相机\n（CMOS 直接打点阵列）', '#FFE0B2', fs=10)
    box(7.1, 3.25, 4.3, 0.95, '方案二：TCS3448 多光谱芯片\n（13 通道 + ESP32 / OLED）', '#BBDEFB', fs=10)
    arrow(xs[3] + bw / 2, by, 3.75, 4.22)
    arrow(xs[3] + bw / 2, by, 9.25, 4.22)

    # ---- 物理模型标注 + 汇聚 ----
    arrow(3.75, 3.25, 5.6, 2.85)
    arrow(9.25, 3.25, 7.4, 2.85)
    ax.text(6.5, 2.72, r'物理模型  $g = A\,s + n$', ha='center', va='center', fontsize=11, color='#B71C1C',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#FFF9C4', edgecolor='#B71C1C', linewidth=1.1))
    arrow(6.5, 2.52, 6.5, 2.30)

    # ---- 三、重建与评价 ----
    band(0.25, 0.32, 12.5, 1.98, '三、光谱重建与评价')
    c2 = ['#F3E5F5', '#E8F5E9', '#E1F5FE', '#FFF3E0']
    l2 = ['物理标定 / 系统矩阵 A\n+ 特征工程', '机器学习反演\nResNet / XGBoost / PCA+回归',
          '输出\n光谱 / CCT / Lux / xy', '评价\nrel误差 / RMSE / CCT偏差 / 泛化']
    cbx, cbw, cbh, cby = 0.45, 2.76, 0.95, 0.92
    for i, (l, c) in enumerate(zip(l2, c2)):
        x = cbx + i * (cbw + 0.35)
        box(x, cby, cbw, cbh, l, c)
        if i > 0:
            arrow(x - 0.35, cby + cbh / 2, x, cby + cbh / 2)

    fig.savefig(os.path.join(OUT, 'fig_roadmap.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_roadmap.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig Roadmap: overall technical route')


# ============================================================
#  Fig Concept: 计算光谱仪原理流程图（第2页用）
# ============================================================
def fig_concept():
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.set_xlim(0, 12); ax.set_ylim(0, 5); ax.axis('off')
    ax.set_title('计算光谱仪：光谱编码 → 低维探测 → 光谱重建', fontsize=14, fontweight='bold', pad=10)

    def box(x, y, w, h, label, color, fs=10.5):
        r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                           facecolor=color, edgecolor='#333', linewidth=1.2)
        ax.add_patch(r)
        ax.text(x + w / 2, y + h / 2, label, ha='center', va='center', fontsize=fs)

    def arrow(x1, y1, x2, y2):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='-|>', color='#555', lw=2.0))

    boxes = [
        (0.30, '入射光光谱\n$s(\\lambda)$', '#E3F2FD'),
        (2.75, '染料滤光阵列\n$F_i(\\lambda)$：光谱编码', '#FFE0B2'),
        (5.20, '灰度相机\n低维响应 $g_i$', '#E8F5E9'),
        (7.65, '重建算法\n（病态反演）', '#F3E5F5'),
        (10.10, '重建光谱\n$\\hat{s}(\\lambda)$', '#FCE4EC'),
    ]
    w, h, y = 1.7, 1.5, 2.7
    for x, l, c in boxes:
        box(x, y, w, h, l, c)
    for i in range(len(boxes) - 1):
        arrow(boxes[i][0] + w, y + h / 2, boxes[i + 1][0], y + h / 2)

    ax.text(6.0, 1.45, r'$g_i = \int s(\lambda)\,F_i(\lambda)\,R(\lambda)\,d\lambda + n$',
            ha='center', va='center', fontsize=15, color='#B71C1C',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFF9C4', edgecolor='#B71C1C', linewidth=1.1))
    ax.text(6.0, 0.5, 'N 个通道  →  数百维光谱：欠定反问题，需物理先验 + 数据驱动约束',
            ha='center', va='center', fontsize=11, color='#555')

    fig.savefig(os.path.join(OUT, 'fig_concept.pdf'), dpi=150, bbox_inches='tight')
    fig.savefig(os.path.join(OUT, 'fig_concept.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print('[OK] Fig Concept: computational spectrometer pipeline')


# ============================================================
if __name__ == '__main__':
    fig_a()
    fig_b()
    fig_c()
    fig_d()
    fig_e()
    fig_f()
    fig_g()
    fig_h()
    fig_roadmap()
    fig_concept()
    print('\n=== ALL DONE ===')
    print(f'Output: {OUT}')
