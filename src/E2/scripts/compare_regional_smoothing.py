"""Continuous nonnegative multiscale inversion, with channel cross-validation."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import nnls
from audit_optional_blue_peak import GRID, ROOT, rows, peak, write_csv, gaussian_basis
from evaluate_learned_spectrum_prior import load_samples, feature_metrics

out = ROOT / "src/E2/processed/20261201_four_smoothing"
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

def solve(y,keep,weight,regional="uniform"):
    design = mapping[keep]
    penalty = np.zeros((len(bend)+fine.shape[1],basis.shape[1]))
    penalty[:len(bend),:broad.shape[1]] = 0.03*bend
    penalty[len(bend):,broad.shape[1]:] = weight*np.eye(fine.shape[1])
    if regional!="uniform":
        centers=np.arange(405,781,10)
        penalty[len(bend):,broad.shape[1]:] *= np.where((centers>=550)&(centers<=600)&(regional in ("yellow","both")),3.,np.where((centers>=435)&(centers<=465)&(regional in ("blue","both")),0.33,1.))
        mid=np.arange(420,780,20)
        penalty[:len(bend),:broad.shape[1]] *= np.where((mid>=550)&(mid<=600)&(regional in ("yellow","both")),3.,1.)[:,None]
    penalty *= np.linalg.norm(design,2)
    return nnls(np.vstack([design,penalty]),np.r_[y[keep],np.zeros(len(penalty))])[0]

summary,curves=[],{"wavelength_nm":GRID}
for s in load_samples(channels):
    y,ref,label=s["observed"],s["target"],s["label"]
    weights=(0.01,0.03,0.1,0.3,1.)
    variants=[]
    for regional in ("uniform","blue","yellow","both"):
        scores=[]
        for w in weights:
            residual=[]
            for j in range(len(y)):
                c=solve(y,np.arange(len(y))!=j,w,regional)
                residual.append(mapping[j]@c-y[j])
            scores.append(np.linalg.norm(residual)/np.linalg.norm(y))
        k=np.argmin(scores) if not variants else baseline_k
        if not variants:
            baseline_k=k
        c=solve(y,np.ones(len(y),bool),weights[k],regional)
        variants.append((regional,peak(basis@c)))

    fig,axes=plt.subplots(2,2,figsize=(10,6),sharex=True,sharey=True)
    curves[label+"_reference"]=ref
    for ax,(mode,x) in zip(axes.flat,variants):
        b=(GRID>=550)&(GRID<=600)
        def depth(v):
            return v[(GRID>=435)&(GRID<=465)].max()-v[(GRID>=470)&(GRID<=505)].min()
        m=feature_metrics(x,ref)
        summary.append(dict(sample=label,mode=mode,weight=weights[k],band=np.linalg.norm((x-ref)[b])/np.linalg.norm(ref[b]),depth=depth(x),ref_depth=depth(ref),**m))
        curves[label+"_"+mode]=x
        ax.plot(GRID,ref,label="HPCS")
        ax.plot(GRID,x,"--",label="Reconstruction")
        ax.set(title=f"{mode} | error {m['raw_rel_l2']:.1%}",xlabel="Wavelength (nm)",ylabel="Relative intensity",ylim=(0,1.06))
        ax.legend(fontsize=8)
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(" ","_")+".png"),dpi=150)
    plt.close(fig)
write_csv(out/"summary.csv",summary)
write_csv(out/"spectra.csv",[dict(zip(curves,v)) for v in zip(*curves.values())])
