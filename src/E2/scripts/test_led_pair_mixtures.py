"""Compare two-template interpolation with single-template selection."""
from audit_relative_envelope import reference
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit_optional_blue_peak import BLUE, WIDE, GRID, ROOT, rows, peak, write_csv
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_led_pair_mixtures"
out.mkdir(exist_ok=True)
source = ROOT / "src/E2/processed/20261201_peak_profiles/spectra.csv"
previous = rows(source)
cal = rows(ROOT / "src/E2/processed/20261201_candidate_replay/visible_R_from_candidate.csv")
channels = [k for k in cal[0] if k not in ("wavelength_nm","f8","nir")]
operator = np.array([np.interp(GRID,[float(r["wavelength_nm"]) for r in cal],[float(r[k]) for r in cal]) for k in channels])
operator[:,[0,-1]] *= 0.5
samples = load_samples(channels)
summary, curves = [], {"wavelength_nm":GRID}
details = []
files = sorted((ROOT/"unarchived").glob("OHS-20*.csv"))
files = [p for p in files if b"2026-12-01" in p.read_bytes()]
assert len(files)==10
templates = np.stack([peak(reference(p)) for p in files])
assert np.isfinite(templates).all()
mixtures=[]
names=[]
for i in range(len(files)):
    for j in range(i):
        for w in np.arange(1,20)/20:
            mixtures.append(w*templates[i]+(1-w)*templates[j])
            names.append(f"{files[i].stem}*{w:.2f}+{files[j].stem}*{1-w:.2f}")
for sample in samples:
    label, y, ref = sample["label"], sample["observed"], sample["target"]
    base = np.array([float(r[label+"_background"]) for r in previous])
    candidates = [base]
    for center in range(435,476,5):
        for sigma in (4,6,9,12):
            g = np.exp(-0.5*((GRID-center)/sigma)**2)
            candidates.extend(base + a*g for a in np.arange(0.01,3.01,0.01))
    library = np.array(candidates)
    library=np.vstack([library,templates])
    cutoff=len(library)
    library=np.vstack([library,mixtures])
    pred = library@operator.T
    scale = (pred@y)/(pred**2).sum(axis=1)
    loss = np.sum((pred*scale[:,None]-y)**2,axis=1)/(y@y)
    normalized = library/library.max(axis=1,keepdims=True)
    errors = np.linalg.norm(normalized-ref,axis=1)/np.linalg.norm(ref)
    before=loss[:cutoff].argmin()
    selected=loss.argmin()
    origin=names[selected-cutoff] if selected>=cutoff else "previous candidate"
    summary.append(dict(sample=label,before=errors[before],after=errors[selected],source=origin))
    curves[label+"_reconstructed"]=normalized[selected]
    curves[label+"_reference"]=ref
    fig,axes=plt.subplots(1,2,figsize=(10,3.4),sharey=True)
    for ax,i,title in zip(axes,[before,selected],["Single-template library","Pair-mixture library"]):
        ax.plot(GRID,ref,label="HPCS")
        ax.plot(GRID,normalized[i],"--",label="Reconstruction")
        ax.set(title=f"{title} | {errors[i]:.1%}",xlabel="Wavelength (nm)")
        ax.legend()
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=150)
    plt.close(fig)
write_csv(out/"summary.csv",summary)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])

