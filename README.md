# Perturb-Seq-Transfer-ML-for-Prediction
Machine learning models for prediction applications in unrelated data.

# In this package:
This package contains Jupyter notebook code for pre-processing perturbational single cell RNA sequencing, or Perturb-Seq, data in order to train a multi layer perceptron classifier for the purpose of classifying cells into functionally annotated clusters based on gene expression.
There are two sets of notebooks and two sets of data: That from the original 2016 Perturb-Seq paper (PS_2016) and that from the 2022 Genome-Wide Perturb-Seq study (GWPS). They are not dependent upon each other, and you may choose to work with either or both. For each package, please use the notebooks in the order they are listed below.

**Python version:** Python 3.11.5
# Conda Environment:
The *environment.yml* file contains the necessary packages for the perturb_seq environment used by the notebooks. After downloading it, open a conda console and install it using the following commands:

conda env create -f /path/to/your/environment.yml

conda activate perturb_seq

python -m ipykernel install --user --name=perturb_seq

A list of links to installation documentation may be found in the file perturb_seq_env.txt

# PS_2016 Package
### Paper and Data locations:

https://pubmed.ncbi.nlm.nih.gov/27984732/  
**https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90063**

From the bold link, and unzip the *GSE90063_RAW.tar* file in your working directory. 


**Data Formatter Notebook**  
This notebook addresses two pre-existing issues with the GEO data. First, the files are named unconventionally, so they must be renamed. “cellnames” must be changes to “barcodes”, “genenames” must be changed to “features”, and the mtx files must have “matrix” annotated into the name.  
For example:  
*GSM2396856_dc_3hr_genenames.csv* must be renamed *GSM2396856_dc_3hrfeatures.csv*  
*GSM2396856_dc_3hr_cellnames.csv* must be renamed *GSM2396856_dc_3hrbarcodes.csv*  
*GSM2396856_dc_3hr.mtx* must be renamed *GSM2396856_dc_3hrmatrix.mtx*  
Second, the human data contained in the downloaded files is not formatted properly and has the wrong number of dimentions. This notebook addresses that issue so that it can be processed in the same manner as the mouse data. 


**Catalogue Creator Notebook**  
This notebook creates catalogues of unique lists of all cells by barcode in a dataset, and aligns a list of every sgRNA that infected a given cell. The output is saved as a CSV. The document also performs an automated preliminary analysis of the data set which breaks down the distribution of sgRNA infections. This is especially useful on the datasets which exhibit multiplicity of infection (MOI).

**Cluster Calculator Notebook**  
This notebook creates AnnData Objects from the dataset files and annotates the catalogues as observations. It then performs Scanpy leiden clustering in order to examine and graphically represent the influence of sgRNA infection on the clusters.The cluster to which each cell is assigned is then annotated as an observation in the AnnData object. This notebook also creates a map of the sgRNA enrichment found in each cluster with both numerical and visual CSV outputs.

# GWPS Package
### Paper and Data locations:
https://www.cell.com/cell/fulltext/S0092-8674(22)00597-9?_returnURL=https%3A%2F%2Flinkinghub.elsevier.com%2Fretrieve%2Fpii%2FS0092867422005979%3Fshowall%3Dtrue  
https://gwps.wi.mit.edu/  
**https://plus.figshare.com/articles/dataset/_Mapping_information-rich_genotype-phenotype_landscapes_with_genome-scale_Perturb-seq_Replogle_et_al_2022_processed_Perturb-seq_datasets/20029387**  

From the bold link, download the datasets you will be working with or select “download all” and place the files in your working directory

**WGPS Clustering Notebook**  
This notebook filters and clusters the existing .h5ad files based on their sgRNA infections. It also removes non-targeting cells from the dataset in order to reduce dilution. The cluster to which each cell is assigned is then annotated as an observation in the AnnData object before saving the AnnData object as “mod” + the original name. 

**MLP Classifier Notebook**  
This notebook sets up and trains a sklearn.neural_network.MLPClassifier on the data by using the annotated leiden clusters as labels, drastically reducing the number of possible classes from the thousands of targeted genes and thereby greatly increasing accuracy. 


