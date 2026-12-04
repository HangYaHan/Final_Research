"""Plot band-edge scenarios using only measured R3 response values."""

from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main():
    processed = Path(__file__).resolve().parents[1] / 'processed'
    source = processed / '20261117_E2_mono_three_runs_replot/data/R3_R_response.csv'
    out = processed / '20261201_tcs3448_measured_edge_scenarios'
    out.mkdir(exist_ok=True)
    r3 = np.genfromtxt(source, delimiter=',', names=True)
    wave = r3['wavelength_nm']
    channels = r3.dtype.names[1:]
    rows = ['channel,wavelength_nm,constant_scenario,local_linear_scenario']
    fig, axes = plt.subplots(4, 4, figsize=(13, 8), sharex=True)
    for ax, channel in zip(axes.flat, channels):
        y = r3[channel]
        peak = y.max()
        ax.plot(wave, y / peak, color='#146083', label='R3 measured')
        for samples, outside, edge in ((slice(0, 3), np.arange(380, 400, 10), 400),
                                       (slice(-3, None), np.arange(810, 901, 10), 800)):
            boundary = y[wave == edge].item()
            slope = np.polyfit(wave[samples], y[samples], 1)[0]
            distance = outside - edge
            near = np.abs(distance) <= 20
            linear = np.maximum(0, boundary + slope * distance[near])
            ax.axvline(edge, color='0.75', lw=.8)
            ax.plot(np.r_[edge, outside], np.full(outside.size + 1, boundary / peak), ':',
                    color='#6e606f', label='Hold boundary value')
            ax.plot(np.r_[edge, outside[near]], np.r_[boundary, linear] / peak, '--',
                    color='#b14d1e', label='Local linear scenario (20 nm)')
            for i, w in enumerate(outside):
                estimate = f'{linear[i]:.10g}' if near[i] else ''
                rows.append(f'{channel},{w},{boundary:.10g},{estimate}')
        ax.set_title(channel.upper(), loc='left')
        ax.set_xlim(375, 905)
        ax.tick_params(labelbottom=True, labelsize=8)
    for ax in axes.flat[len(channels):]:
        ax.set_visible(False)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles[:3], labels[:3], loc='lower center', ncol=3, frameon=False, bbox_to_anchor=(.5, .03))
    fig.suptitle('TCS3448 band edges | R3 data only')
    fig.supxlabel('Wavelength (nm)', y=.023)
    fig.supylabel('Response / measured channel peak (plot only)')
    fig.tight_layout(rect=(.035, .10, 1, .94))
    fig.savefig(out / 'measured_edge_scenarios.png', dpi=170)
    (out / 'outside_response_scenarios.csv').write_text('\n'.join(rows) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
