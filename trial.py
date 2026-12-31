import json, numpy as np
from field_map import *
DEG=14; rng=np.random.default_rng(7); out={}
zf=np.linspace(-1,1,121); pf=np.arange(180)*2*np.pi/180; Z,P=np.meshgrid(zf,pf); fine=design(Z.ravel(),P.ravel(),DEG)
A={a:design(*array_points(24,a),DEG) for a in (6,12,16,24,32,36)}
def fitdeg(a): return min(DEG,(a-1)//2)
F={a:(design(*array_points(24,a),fitdeg(a)),fitdeg(a)) for a in A}
fineF={d:design(Z.ravel(),P.ravel(),d) for d in {fitdeg(a) for a in A}}
for name,low,ratio in (("before shimming",60,.62),("after shimming",1.5,.62)):
    r={a:[] for a in A}; fit={a:[] for a in A}; T=[]
    for _ in range(400):
        c=magnet(rng,DEG,low,ratio); true=peak_to_peak(fine@c); T.append(true)
        for a in A:
            v=A[a]@c+rng.normal(0,.1,A[a].shape[0]); r[a].append(peak_to_peak(v)/true)
            D,d=F[a]; k=np.linalg.lstsq(D,v,rcond=None)[0]; fit[a].append(peak_to_peak(fineF[d]@k)/true)
    out[name]={"true_ppm_median":round(float(np.median(T)),1),**{str(a):{"seen_mean":round(float(np.mean(r[a])),3),"seen_worst":round(float(np.min(r[a])),3),"under_90":round(float(np.mean(np.array(r[a])<.9)),3),"fit_mean":round(float(np.mean(fit[a])),3),"fit_worst_err":round(float(np.max(np.abs(np.array(fit[a])-1))),3),"fit_off_10":round(float(np.mean(np.abs(np.array(fit[a])-1)>.1)),3)} for a in A}}
json.dump(out,open("results.json","w"),indent=1); print(json.dumps(out,indent=0))
# le defaut invisible : ordre 12 avec 12 positions
for a in (12,24,36):
    z,p=array_points(24,a); print(a, 'defaut m=12 de 5 ppm, ecart lu autour de l axe', round(max(peak_to_peak(5*wave(12,12,z,p)[z==zz]) for zz in set(z)),2), 'vrai', round(peak_to_peak(5*wave(12,12,np.zeros(360),np.linspace(0,2*np.pi,360))),2))
