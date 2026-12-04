"""Refit background and peak without the held channel; evaluate its unseen reading."""
from scipy.optimize import nnls
from audit_optional_blue_peak import gaussian_basis, PRIMARY
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit_optional_blue_peak import BLUE, WIDE, GRID, ROOT, rows, peak, write_csv
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_peak_channel_holdout"
out.mkdir(exist_ok=True)
cal = rows(ROOT / "src/E2/processed/20261201_candidate_replay/visible_R_from_candidate.csv")
channels = [k for k in cal[0] if k not in ("wavelength_nm","f8","nir")]
operator = np.array([np.interp(GRID,[float(r["wavelength_nm"]) for r in cal],[float(r[k]) for r in cal]) for k in channels])
operator[:,[0,-1]] *= 0.5
samples = load_samples(channels)
summary, curves = [], {"wavelength_nm":GRID}
broad=gaussian_basis(np.arange(400,781,20),20)
for s in samples:
    label,y,ref=s["label"],s["observed"],s["target"]
    if label not in ("LED B","LED C","S00129"):
        continue
    group=[]
    for omitted in ["all"]+channels:
        keep=np.array([c!=omitted for c in channels])
        mapping=operator[keep]@broad
        penalty=PRIMARY*np.linalg.norm(mapping,2)*np.diff(np.eye(broad.shape[1]),n=2,axis=0)
        coef=nnls(np.vstack([mapping,penalty]),np.r_[y[keep],np.zeros(len(penalty))])[0]
        base=peak(broad@coef)
        candidates=[base]
        for center in range(435,476,5):
            for sigma in (4,6,9,12):
                g=np.exp(-0.5*((GRID-center)/sigma)**2)
                candidates.extend(base+a*g for a in np.arange(0.01,3.01,0.01))
        library=np.array(candidates)
        pred=library@operator.T
        train=pred[:,keep]
        scale=(train@y[keep])/(train**2).sum(axis=1)
        i=np.argmin(np.linalg.norm(train*scale[:,None]-y[keep],axis=1))
        curve=peak(library[i])
        signed=(pred[i]*scale[i]-y)[~keep]
        record=dict(sample=label,omitted=omitted,held_pred_minus_obs=signed.item() if signed.size else None,**feature_metrics(curve,ref))
        group.append(record)
        summary.append(record)
        curves[label+"_"+omitted]=curve
    fig,axes=plt.subplots(2,1,figsize=(8,5),sharex=True)
    for ax,key,title in zip(axes,["raw_rel_l2","blue_to_broad_ratio"],["Relative spectral error","Blue / broad peak height"]):
        ax.bar([r["omitted"] for r in group],[r[key] for r in group])
        ax.set_ylabel(title)
    axes[1].axhline(group[0]["reference_blue_to_broad_ratio"],ls="--",color="black",label="HPCS")
    axes[1].legend()
    axes[1].set_xlabel("Omitted channel (all = full model)")
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=160)
    plt.close(fig)
write_csv(out/"summary.csv",summary)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])
