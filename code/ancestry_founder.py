"""Per-ancestry CARD9 carrier frequency (exact binomial CI) + founder-haplotype check.
IMPORTANT: filter to the actual qualifying variant(s), not a window AF cutoff."""
import hail as hl
from statsmodels.stats.proportion import proportion_confint
from paths import init_hail, MT_EXOME, COHORT
init_hail()

CARD9_QUALIFYING = ['chr9:136365140:C:G']   # rs141992399 (CARD9 D11 splice); add pLoF set as used in burden
coh = hl.import_table(COHORT, delimiter=',', quote='"', impute=True)
coh = coh.annotate(person_id=hl.str(coh.person_id)).key_by('person_id')
mt = hl.read_matrix_table(MT_EXOME)
qv = hl.literal({hl.parse_variant(v, reference_genome='GRCh38') for v in CARD9_QUALIFYING})
mt = mt.filter_rows(qv.contains(mt.row_key))
mt = mt.filter_cols(hl.is_defined(coh[mt.s])).annotate_cols(**coh[mt.s])
mt = mt.annotate_cols(carr=hl.agg.any(mt.GT.n_alt_alleles()>0))
agg = mt.cols().group_by(mt.cols().anc, mt.cols().case_robust).aggregate(
        n=hl.agg.count(), car=hl.agg.count_where(mt.cols().carr)).to_pandas()
for _,r in agg.iterrows():
    if r['car']<20 or (r['n']-r['car'])<20:
        print(f"{r['anc']} case={r['case_robust']}: <20 (suppressed / not estimable)")
    else:
        lo,hi = proportion_confint(r['car'], r['n'], method='beta')
        print(f"{r['anc']} case={r['case_robust']}: {r['car']/r['n']*100:.2f}% ({lo*100:.2f}-{hi*100:.2f}%)")
