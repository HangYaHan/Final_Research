"""Profile a blue component on the fitted background using training-lamp ratio bounds."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit_optional_blue_peak import BLUE, WIDE, GRID, ROOT, rows, peak, write_csv
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_peak_rule_comparison"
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
    candidates = [base]
    for center in range(435,476,5):
        for sigma in (4,6,9,12):
            g = np.exp(-0.5*((GRID-center)/sigma)**2)
            candidates.extend(base + a*g for a in np.arange(0.01,3.01,0.01))
    library = np.array(candidates)
    ratios = library[:,BLUE].max(axis=1)/library[:,WIDE].max(axis=1)
    distance = np.maximum.reduce([low-ratios, ratios-high, np.zeros_like(ratios)])
    pred = library@operator.T
    scale = (pred@y)/(pred**2).sum(axis=1)
    loss = np.sum((pred*scale[:,None]-y)**2,axis=1)/(y@y)
    feasible = distance < 1e-10
    choices = {"free":loss.argmin(),"hard":np.where(feasible,loss,np.inf).argmin() if feasible.any() else 0}
    for weight in (0.001,0.01,0.1):
        choices["soft_"+str(weight)] = (loss+weight*distance**2).argmin()
    fig,axes = plt.subplots(1,3,figsize=(12,3.3),sharey=True)
    for method,i in choices.items():
        fitted = peak(library[i])
        curves[label+"_"+method]=fitted
        summary.append(dict(sample=label,method=method,low=low,high=high,fallback=method=="hard" and not feasible.any(),channel_residual=np.sqrt(loss[i]),**feature_metrics(fitted,ref)))
        if method in ("free","hard","soft_0.01"):
            ax = axes[("free","hard","soft_0.01").index(method)]
            ax.plot(GRID,ref,label="HPCS")
            ax.plot(GRID,fitted,"--",label="Fit")
            ax.set(title=method+(" (fallback)" if method=="hard" and not feasible.any() else ""),xlabel="Wavelength (nm)",ylim=(0,1.06))
            ax.legend(fontsize=8)
    axes[0].set_ylabel("Peak-normalized intensity")
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=160)
    plt.close(fig)
write_csv(out/"summary.csv",summary)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])
