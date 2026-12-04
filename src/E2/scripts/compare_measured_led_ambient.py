"""Compare measured LED and ambient channel profiles and paired HPCS spectra."""

import json

import matplotlib
import numpy as np

from audit_relative_envelope import GRID, RESPONSE, ROOT, peak, reference, rows, write_csv
from evaluate_learned_spectrum_prior import load_samples

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def unit(vector):
    return vector / np.linalg.norm(vector)


def main():
    processed = ROOT / "src/E2/processed"
    out = processed / "20261202_measured_led_ambient"
    channels = [key for key in rows(RESPONSE)[0] if key != "wavelength_nm"]
    visible = np.array([key != "nir" for key in channels])
    active = np.array([key not in ("f8", "nir") for key in channels])
    samples = load_samples(channels)
    indoor = json.loads((processed / "20261127_new_indoor_envelope/metrics.json").read_text(
        encoding="utf-8"
    ))
    paths = [case["file"] for case in indoor["cases"]]
    indoor_references = [peak(reference(ROOT / path)) for path in paths]
    frames = rows(ROOT / indoor["tcs"])
    if len({(row["atime"], row["astep"], row["gain_idx"]) for row in frames}) != 1 or any(
        row["gain_idx"] != row["again_status"] or row["als_valid"] != "1"
        or any(row[key] != "0" for key in ("sat", "asat", "dsat", "frame_sat"))
        for row in frames
    ):
        raise ValueError("Invalid indoor ambient exposure or frame")
    indoor_counts = np.array([[float(row[key]) for key in channels] for row in frames]).mean(axis=0)
    ambient = samples[3:] + [dict(label="Indoor ambient", tcs=indoor["tcs"], hpcs=" | ".join(paths),
                                  observed=indoor_counts, target=peak(np.mean(indoor_references, axis=0)))]
    ranking = []
    for led in samples[:3]:
        for scene in ambient:
            a, b = led["observed"], scene["observed"]
            x, y = led["target"], scene["target"]
            ranking.append(dict(
                led=led["label"], ambient=scene["label"], led_tcs=led["tcs"], led_hpcs=led["hpcs"],
                ambient_tcs=scene["tcs"], ambient_hpcs=scene["hpcs"],
                distance_visible12=np.linalg.norm(unit(a[visible]) - unit(b[visible])),
                distance_active11=np.linalg.norm(unit(a[active]) - unit(b[active])),
                distance_all13=np.linalg.norm(unit(a) - unit(b)),
                spectral_rms=np.sqrt(np.mean((x - y) ** 2)),
            ))
    ranking.sort(key=lambda row: row["distance_visible12"])
    field = next(row for row in ranking if row["ambient"].startswith("S"))
    indoor_case = next(row for row in ranking if row["ambient"] == "Indoor ambient"
                       and row["led"] == field["led"])
    out.mkdir(exist_ok=True)
    write_csv(out / "ranking.csv", ranking)
    fig, axes = plt.subplots(2, 2, figsize=(12, 7), layout="constrained")
    for column, item, scene_title in zip(
        axes.T, (field, indoor_case), ("Corridor ambient S00126", "Indoor ambient (LED-dominated)")
    ):
        led = next(sample for sample in samples if sample["label"] == item["led"])
        scene = next(sample for sample in ambient if sample["label"] == item["ambient"])
        tag = scene["label"].replace(" ", "_")
        a, b = (unit(sample["observed"][visible]) for sample in (led, scene))
        x, y = led["target"], scene["target"]
        write_csv(out / f"{tag}_spectra.csv", [
            dict(wavelength_nm=nm, led=first, ambient=second)
            for nm, first, second in zip(GRID, x, y)
        ])
        write_csv(out / f"{tag}_channels.csv", [
            dict(channel=key, led_count=raw_a, ambient_count=raw_b,
                 led_normalized=first, ambient_normalized=second)
            for key, raw_a, raw_b, first, second in zip(
                np.array(channels)[visible], led["observed"][visible], scene["observed"][visible], a, b
            )
        ])
        spec, sensor = column
        spec.plot(GRID, x, color="#00639b", label=led["label"])
        spec.plot(GRID, y, "--", color="#ad4d08", label=scene_title)
        spec.set(title=f"HPCS spectra | RMS difference {item['spectral_rms']:.3f}",
                 xlabel="Wavelength (nm)", ylabel="Peak-normalized intensity",
                 xlim=(400, 780), ylim=(0, 1.06))
        spec.legend()
        sensor.plot(np.array(channels)[visible], a, "o-", color="#00639b")
        sensor.plot(np.array(channels)[visible], b, "x--", color="#ad4d08")
        sensor.set(title=f"Measured TCS profiles | L2 distance {item['distance_visible12']:.3f}",
                   ylabel="Unit-L2 channel reading", ylim=(0, 0.68))
        for ax in column:
            ax.grid(alpha=0.2)
    fig.savefig(out / "comparison.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
