"""Extend R3 for visualization, using a datasheet shape only for F1 and NIR."""

import csv
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def extrapolate(wave, response, outside, short, prior=None):
    edge = 0 if short else -1
    distance = outside - wave[edge]
    if prior is not None:
        center, width = prior
        exponent = ((outside - center) ** 2 - (wave[edge] - center) ** 2) / width**2
        return response[edge] * np.exp(-4 * np.log(2) * exponent)
    window = slice(0, 3) if short else slice(-3, None)
    slope = np.polyfit(wave[window], response[window], 1)[0]
    return np.maximum(0, response[edge] + slope * np.clip(distance, -20, 20))


def main():
    processed = Path(__file__).resolve().parents[1] / 'processed'
    source = processed / '20261117_E2_mono_three_runs_replot/data/R3_R_response.csv'
    out = processed / '20261201_tcs3448_measured_edge_scenarios'
    out.mkdir(exist_ok=True)
    r3 = np.genfromtxt(source, delimiter=',', names=True)
    channels = r3.dtype.names[1:]
    wave = r3['wavelength_nm']
    np.testing.assert_array_equal(wave, np.arange(400, 801, 10))
    matrix_grid = np.arange(380, 901, 10)
    matrix_rows = []
    fig, axes = plt.subplots(4, 4, figsize=(13, 8), sharex=True, sharey=True)
    styles = {'measured': ('#145879', '-'), 'edge_extrapolation': ('#a95226', '--'),
              'datasheet_assisted': ('#744388', '--')}
    with (out / 'r3_extended_response.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['channel', 'wavelength_nm', 'response', 'normalized_response', 'source'])
        for ax, channel in zip(axes.flat, channels):
            y = r3[channel]
            sides = []
            for short, grid in ((True, np.arange(380, 400)), (False, np.arange(801, 901))):
                prior = {('f1', True): (407, 28), ('nir', False): (855, 61)}.get((channel, short))
                method = 'datasheet_assisted' if prior is not None else 'edge_extrapolation'
                sides.append((grid, extrapolate(wave, y, grid, short, prior), method))
            peak = max(y.max(), *(values.max() for _, values, _ in sides))
            ax.axvspan(380, 400, color='#f3efe9')
            ax.axvspan(800, 900, color='#f3efe9')
            ax.plot(wave, y / peak, color=styles['measured'][0], marker='.', ms=2, lw=1.6)
            for i, (grid, values, method) in enumerate(sides):
                edge = 0 if i == 0 else -1
                color, linestyle = styles[method]
                ax.plot(np.r_[wave[edge], grid], np.r_[y[edge], values] / peak,
                        color=color, ls=linestyle, lw=1.5)
            for grid, values, method in (sides[0], (wave, y, 'measured'), sides[1]):
                writer.writerows((channel, int(w), v, v / peak, method) for w, v in zip(grid, values))
            # A includes the wavelength step, using the original R3 convention.
            full_grid = np.concatenate((sides[0][0], wave, sides[1][0]))
            full_response = np.concatenate((sides[0][1], y, sides[1][1]))
            matrix_rows.append([channel, *(10 * full_response[np.searchsorted(full_grid, matrix_grid)])])
            ax.set_title(channel.upper(), loc='left', fontweight='bold')
            ax.set(xlim=(375, 905), ylim=(-.03, 1.08), xticks=[400, 500, 600, 700, 800, 900])
            ax.tick_params(labelbottom=True, labelsize=8)
            ax.grid(axis='y', alpha=.2)
    for ax in axes.flat[len(channels):]:
        ax.set_visible(False)
    labels = ['R3 measured', 'R3 edge trend (20 nm), then held', 'R3-anchored datasheet shape (F1 / NIR)']
    handles = [Line2D([0], [0], color=color, ls=ls) for color, ls in styles.values()]
    fig.legend(handles, labels, loc='lower center', bbox_to_anchor=(.5, .045), ncol=3, frameon=False)
    fig.suptitle('TCS3448 | R3 measured response and band-edge extrapolation', fontweight='bold')
    fig.supxlabel('Wavelength (nm)', y=.025)
    fig.supylabel('Response / channel peak across measured and extrapolated range')
    fig.tight_layout(rect=(.035, .105, 1, .94))
    fig.savefig(out / 'r3_extended_response.png', dpi=170)
    with (out / 'R3_A_extended_380-900_step10.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['channel', *matrix_grid])
        writer.writerows(matrix_rows)


if __name__ == '__main__':
    main()
