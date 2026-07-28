"""Figure 1A forest + CD-pure vs UC-pure heterogeneity. Reads firth_*.csv on the Workbench."""
import numpy as np, pandas as pd
from scipy.stats import chi2
from paths import GWBURDEN

def card9(fn):
    for pre in ('results/',''):
        try: d = pd.read_csv(GWBURDEN+pre+fn); break
        except Exception: d = None
    return d[d['gene']=='CARD9'].iloc[0]

pure_cd, pure_uc = card9('tier1_pure_CD.csv'), card9('tier1_pure_UC.csv')
def beta_se(r): return np.log(r['OR']), (np.log(r['hi'])-np.log(r['lo']))/(2*1.96)
bc,sc = beta_se(pure_cd); bu,su = beta_se(pure_uc)
w = [1/sc**2, 1/su**2]; bfix = np.average([bc,bu], weights=w)
Q = sum(wi*(bi-bfix)**2 for wi,bi in zip(w,[bc,bu]))
print(f"Cochran Q={Q:.3f}, P={chi2.sf(Q,1):.3f}, I2={max(0,(Q-1)/Q)*100:.1f}%")
