"""Compare channel-selected and reference-selected spectra on the identical fixed-background grid."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit_optional_blue_peak import BLUE, WIDE, GRID, ROOT, rows, peak, write_csv
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_peak_library_oracle"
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
for sample in samples:
    label, y, ref = sample["label"], sample["observed"], sample["target"]
    base = np.array([float(r[label+"_background"]) for r in previous])
    candidates = [base]
    for center in range(435,476,5):
        for sigma in (4,6,9,12):
            g = np.exp(-0.5*((GRID-center)/sigma)**2)
            candidates.extend(base + a*g for a in np.arange(0.01,3.01,0.01))
    library = np.array(candidates)
    pred = library@operator.T
    scale = (pred@y)/(pred**2).sum(axis=1)
    loss = np.sum((pred*scale[:,None]-y)**2,axis=1)/(y@y)
    normalized = library/library.max(axis=1,keepdims=True)
    errors = np.linalg.norm(normalized-ref,axis=1)/np.linalg.norm(ref)
    chip, oracle = loss.argmin(), errors.argmin()
    frames = np.array([[float(r[k]) for k in channels] for r in rows(ROOT/sample["tcs"])])
    spread = frames.std(axis=0,ddof=1) if len(frames)>1 else [None]*len(channels)
    expected = pred*scale[:,None]
    truth = operator@ref
    truth *= (truth@y)/(truth@truth)
    for j,k in enumerate(channels):
        details.append(dict(sample=label,channel=k,observed=y[j],chip=expected[chip,j],oracle=expected[oracle,j],delta=expected[oracle,j]-expected[chip,j],frame_sd=spread[j],reference_forward_minus_observed=truth[j]-y[j]))
    summary.append(dict(sample=label,n_frames=len(frames),chip_error=errors[chip],oracle_error=errors[oracle],chip_residual=np.sqrt(loss[chip]),oracle_residual=np.sqrt(loss[oracle]),reference_forward_residual=np.linalg.norm(truth-y)/np.linalg.norm(y)))
    fig,axes=plt.subplots(1,2,figsize=(10,3.4),sharey=True)
    for ax,(name,i) in zip(axes,[("Channel-selected",chip),("HPCS-selected",oracle)]):
        curves[label+"_"+name]=normalized[i]
        ax.plot(GRID,ref,label="HPCS")
        ax.plot(GRID,normalized[i],"--",label="Candidate")
        ax.set(title=f"{name} | error {errors[i]:.1%}",xlabel="Wavelength (nm)",ylim=(0,1.05))
        ax.legend(fontsize=8)
    axes[0].set_ylabel("Peak-normalized intensity")
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=160)
    plt.close(fig)
write_csv(out/"summary.csv",summary)
write_csv(out/"channels.csv",details)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])
