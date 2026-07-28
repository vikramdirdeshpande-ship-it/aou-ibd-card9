# Copy to paths.py and fill in your project/bucket IDs. paths.py is gitignored.
PROJECT   = "<YOUR_GOOGLE_PROJECT>"
GWBURDEN  = "gs://<YOUR_STAGING_BUCKET>/ibd_gwburden/"
COHORT    = GWBURDEN + "ibd_cohort_for_cluster.csv"
MT_EXOME  = "gs://vwb-aou-datasets-controlled/v9/wgs/short_read/snpindel/exome/splitMT/hail.mt"  # AoU v9 public path

def init_hail():
    import hail as hl
    hl.init(default_reference='GRCh38',
            spark_conf={'spark.hadoop.fs.gs.requester.pays.mode':'CUSTOM',
                        'spark.hadoop.fs.gs.requester.pays.buckets':'vwb-aou-datasets-controlled',
                        'spark.hadoop.fs.gs.requester.pays.project.id':PROJECT})
    return hl
