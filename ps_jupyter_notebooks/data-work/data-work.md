# Working with AnnData & Clustering
## WGPS (Whole-Genome Perturb-Seq) Clustering
- [/clustering/](./clustering/) - Creates clusters with filtered data using PCA (Principal Component Analysis, ML technique for reducing dimensionality) and the Leiden algorithm.
## General
- [Analyzinator](Analyzinator.ipynb) - Analyzes cell clusters to find top genes and perturbations.
- [GLDS_adata](GLDS_adata.ipynb) - Formats GLDS (NASA GeneLab Data System) data to match a reference dataset's genes in AnnData format.
- [validate](validate.ipynb) - Validates clustering stability using repeated random subsampling.
- [wgps_filtering](wgps_filtering.ipynb) - Filters data (clusters the existing .h5ad files based on their sgRNA infections) and removes non-targeting control cells.

## Experimental
- [/experimental/](./experimental/) - Larger sandbox file.