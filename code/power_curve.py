"""Figure 1C: IBD cases required for 80% power vs CARD9 allele frequency, by ancestry."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.stats import norm

def power(ncase, af, OR, ratio=5, alpha=0.05/PANEL_N):
    nctrl = ncase*ratio
    se = np.sqrt(1/(2*ncase*af*(1-af)) + 1/(2*nctrl*af*(1-af)))
    return norm.cdf(abs(np.log(OR))/se - norm.isf(alpha/2))

PANEL_N = 130          # size of the pre-specified IBD candidate-gene panel
cases = np.arange(200, 12001, 100)
fig, ax = plt.subplots(figsize=(6,4))
for af, lab in [(0.014,'European 1.40%'), (0.0046,'Admixed American 0.46%'), (0.0026,'African 0.26%')]:
    ax.plot(cases, [power(n, af, 0.53) for n in cases], label=lab)
ax.axhline(0.8, ls='--', c='grey')
ax.set_xlabel('IBD cases (5:1 controls)'); ax.set_ylabel('Power (CARD9 OR 0.53)')
ax.legend(); plt.tight_layout(); plt.savefig('figure1C_power.png', dpi=300)
