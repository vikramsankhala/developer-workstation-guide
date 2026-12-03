import scanpy as sc, anndata as ad, numpy as np
X=np.random.default_rng(0).poisson(1.0,(50,200)).astype("float32"); X[:5]=0
a=ad.AnnData(X); sc.pp.filter_cells(a,min_genes=20); print(a.n_obs)
