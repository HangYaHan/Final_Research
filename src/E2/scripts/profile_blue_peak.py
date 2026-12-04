"""Compare blue-peak candidates against repeated frames and raw HPCS spectra."""
from pathlib import Path
import numpy as np
from scipy.optimize import nnls
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from evaluate_learned_spectrum_prior import load_samples, feature_metrics
from audit_optional_blue_peak import GRID, PRIMARY, gaussian_basis, peak, rows, write_csv, ROOT

out = ROOT / "src/E2/processed/20261201_peak_profiles"
out.mkdir(exist_ok=True)
cal = rows(ROOT / "src/E2/processed/20261201_tcs3448_band_extension/A_candidate_380-900_step10.csv")
channels = [r["channel"] for r in cal if r["channel"] not in ("f8", "nir")]
wl = np.arange(400, 781, 10)
operator = np.array([np.interp(GRID, wl, [float(r[str(w)])/10 for w in wl]) for r in cal if r["channel"] in channels])
operator[:, [0,-1]] *= 0.5
broad = gaussian_basis(np.arange(400,781,20),20)
penalty = PRIMARY*np.linalg.norm(operator@broad,2)*np.diff(np.eye(broad.shape[1]),n=2,axis=0)
summary, profiles, curves = [], [], {"wavelength_nm":GRID}
for s in load_samples(channels):
    label, y, ref = s["label"], s["observed"], s["target"]
    frames = np.array([[float(r[c]) for c in channels] for r in rows(ROOT/s["tcs"])])
    norm = np.linalg.norm(y)
    scatter = np.sqrt(np.mean(np.sum((frames-y)**2,axis=1)))/norm
    candidates = []
    for center,width in [(0,0)]+[(c,w) for c in range(435,476,5) for w in (4,6,9,12)]:
        basis = broad if not center else np.column_stack([broad, gaussian_basis(np.array([center]),width)])
        reg = np.pad(penalty, ((0,0),(0,basis.shape[1]-broad.shape[1])))
        mapping = operator@basis
        coef = nnls(np.vstack([mapping,reg]),np.r_[y,np.zeros(len(reg))])[0]
        err = np.linalg.norm(mapping@coef-y)/norm
        candidates.append((err,center,width,peak(basis@coef)))
        profiles.append(dict(sample=label,center=center,sigma=width,residual=err))
    base = candidates[0]
    best = min(candidates,key=lambda t:t[0])
    close = [t for t in candidates[1:] if t[0]<=best[0]+scatter]
    metric = feature_metrics(best[3],ref)
    summary.append(dict(sample=label,n=len(frames),scatter=scatter if len(frames)>1 else None,base=base[0],best=best[0],center=best[1],sigma=best[2],near_sigmas=str(sorted({t[2] for t in close})) if len(frames)>1 else None,base_spectral_error=feature_metrics(base[3],ref)["raw_rel_l2"],**metric))
    for name,t in [('background',base[3]),('candidate',best[3]),('HPCS',ref)]:
        curves[label+'_'+name]=t
    fig,axes=plt.subplots(1,2,figsize=(10,3.3),sharey=True)
    for ax,t,title in zip(axes,[base,best],['Broad background','Best channel fit']):
        ax.plot(GRID,ref,label='HPCS',color='#203549')
        ax.plot(GRID,t[3],'--',label='Reconstruction',color='#008276')
        ax.set(title=title,xlabel='Wavelength (nm)',ylim=(0,1.06))
        ax.legend(fontsize=8)
    axes[0].set_ylabel('Peak-normalized intensity')
    fig.suptitle(label)
    fig.tight_layout()
    fig.savefig(out/(label.replace(' ','_')+'.png'),dpi=160)
    plt.close(fig)
write_csv(out/'summary.csv',summary)
write_csv(out/'profiles.csv',profiles)
write_csv(out/'spectra.csv',[dict(zip(curves,v)) for v in zip(*curves.values())])

