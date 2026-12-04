"""Continuous nonnegative multiscale inversion, with channel cross-validation."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import nnls
from audit_optional_blue_peak import GRID, ROOT, rows, peak, write_csv, gaussian_basis
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_conditional_smoothing"
out.mkdir(exist_ok=True)
cal = rows(ROOT / "src/E2/processed/20261201_candidate_replay/visible_R_from_candidate.csv")
channels = [k for k in cal[0] if k not in ("wavelength_nm","f8","nir")]
operator = np.array([np.interp(GRID,[float(r["wavelength_nm"]) for r in cal],[float(r[k]) for r in cal]) for k in channels])
operator[:,[0,-1]] *= 0.5
broad = gaussian_basis(np.arange(400,781,20),20)
fine = gaussian_basis(np.arange(405,781,10),6)
basis = np.column_stack([broad,fine])
mapping = operator@basis
bend = np.diff(np.eye(broad.shape[1]),n=2,axis=0)

def solve(y,keep,weight,regional=False):
    design = mapping[keep]
    penalty = np.zeros((len(bend)+fine.shape[1],basis.shape[1]))
    penalty[:len(bend),:broad.shape[1]] = 0.03*bend
    penalty[len(bend):,broad.shape[1]:] = weight*np.eye(fine.shape[1])
    if regional:
        centers=np.arange(405,781,10)
        penalty[len(bend):,broad.shape[1]:] *= np.where((centers>=550)&(centers<=600),3.,np.where((centers>=435)&(centers<=465),0.33,1.))
        mid=np.arange(420,780,20)
        penalty[:len(bend),:broad.shape[1]] *= np.where((mid>=550)&(mid<=600),3.,1.)[:,None]
    penalty *= np.linalg.norm(design,2)
    return nnls(np.vstack([design,penalty]),np.r_[y[keep],np.zeros(len(penalty))])[0]

summary,curves=[],{"wavelength_nm":GRID}
for s in load_samples(channels):
    y,ref,label=s["observed"],s["target"],s["label"]
    weights=(0.01,0.03,0.1,0.3,1.)
    variants=[]
    for regional in (False,True):
        scores=[]
        for w in weights:
            residual=[]
            for j in range(len(y)):
                c=solve(y,np.arange(len(y))!=j,w,regional)
                residual.append(mapping[j]@c-y[j])
            scores.append(np.linalg.norm(residual)/np.linalg.norm(y))
        k=np.argmin(scores)
        c=solve(y,np.ones(len(y),bool),weights[k],regional)
        variants.append((scores[k],peak(basis@c)))
    base,reg=variants
    use=reg[0]<0.95*base[0]
    fitted=reg[1] if use else base[1]
    metrics=feature_metrics(fitted,ref)
    band=(GRID>=550)&(GRID<=600)
    def band_error(x):
        return np.linalg.norm((x-ref)[band])/np.linalg.norm(ref[band])
    summary.append(dict(sample=label,activated=use,base=feature_metrics(base[1],ref)["raw_rel_l2"],forced=feature_metrics(reg[1],ref)["raw_rel_l2"],band_before=band_error(base[1]),band_after=band_error(fitted),**metrics))
    curves[label+"_fit"]=fitted
    curves[label+"_reference"]=ref
    fig,ax=plt.subplots(figsize=(7,3.5))
    ax.plot(GRID,ref,label="HPCS")
    ax.plot(GRID,fitted,"--",label="Continuous inversion")
    ax.set(title=f"{label} | relative spectral error {metrics['raw_rel_l2']:.1%}",xlabel="Wavelength (nm)",ylabel="Peak-normalized intensity",ylim=(0,1.06))
    ax.legend()
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=165)
    plt.close(fig)
write_csv(out/"summary.csv",summary)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])

