"""Profile a blue component on the fitted background using training-lamp ratio bounds."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit_optional_blue_peak import BLUE, WIDE, GRID, ROOT, rows, peak, write_csv
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_peak_height_holdout"
out.mkdir(exist_ok=True)
source = ROOT / "src/E2/processed/20261201_peak_profiles/spectra.csv"
previous = rows(source)
cal = rows(ROOT / "src/E2/processed/20261201_candidate_replay/visible_R_from_candidate.csv")
channels = [k for k in cal[0] if k not in ("wavelength_nm","f8","nir")]
operator = np.array([np.interp(GRID,[float(r["wavelength_nm"]) for r in cal],[float(r[k]) for r in cal]) for k in channels])
operator[:,[0,-1]] *= 0.5
samples = load_samples(channels)
summary, curves = [], {"wavelength_nm":GRID}
def ratio(x):
    return x[BLUE].max()/x[WIDE].max()

for sample in samples:
    label, y, ref = sample["label"], sample["observed"], sample["target"]
    train = [s for s in samples if s["label"].startswith("LED ") and s["group"] != sample["group"]]
    low, high = np.quantile([ratio(s["target"]) for s in train],[0,1])
    base = np.array([float(r[label+"_background"]) for r in previous])
    free = np.array([float(r[label+"_candidate"]) for r in previous])
    candidates = []
    for center in range(435,476,5):
        for sigma in (4,6,9,12):
            g = np.exp(-0.5*((GRID-center)/sigma)**2)
            # For a fixed background, solve max(blue)/max(wide) by bisection.
            for target in np.linspace(low,high,41):
                if ratio(base)>target+1e-10:
                    continue
                left,right = 0.,1.
                while ratio(base+right*g)<target:
                    right *= 2
                for _ in range(24):
                    mid = (left+right)/2
                    if ratio(base+mid*g)<target:
                        left=mid
                    else:
                        right=mid
                candidates.append(base+right*g)
    if low<=ratio(base)<=high:
        candidates.append(base)
    feasible = bool(candidates)
    if not feasible:
        candidates.append(base)
    library=np.array(candidates)
    predicted=library@operator.T
    scales=(predicted@y)/(predicted**2).sum(axis=1)
    errors=np.linalg.norm(predicted*scales[:,None]-y,axis=1)
    fitted=peak(library[errors.argmin()])
    metrics=feature_metrics(fitted,ref)
    summary.append(dict(sample=label,feasible=feasible,train="|".join(s["label"] for s in train),low=low,high=high,free_error=feature_metrics(free,ref)["raw_rel_l2"],base_error=feature_metrics(base,ref)["raw_rel_l2"],**metrics))
    fig,axes=plt.subplots(1,2,figsize=(10,3.3),sharey=True)
    for ax,(title,curve) in zip(axes,[("Free peak",free),("Training-lamp ratio bounds" if feasible else "No feasible peak: background fallback",fitted)]):
        ax.plot(GRID,ref,label="HPCS")
        ax.plot(GRID,curve,"--",label="Reconstruction")
        ax.set(title=title,xlabel="Wavelength (nm)",ylim=(0,1.06))
        ax.legend(fontsize=8)
    axes[0].set_ylabel("Peak-normalized intensity")
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=160)
    plt.close(fig)
    curves[label+"_bounded"]=fitted
write_csv(out/"summary.csv",summary)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])

