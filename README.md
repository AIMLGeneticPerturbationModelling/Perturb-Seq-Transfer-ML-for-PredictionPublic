# Perturb-Seq-Transfer-ML-for-Prediction
Machine learning models for prediction applications in unrelated data.

# In this package:
This package contains Jupyter notebook code for pre-processing perturbational single cell RNA sequencing, or Perturb-Seq, data in order to train a multi layer perceptron classifier for the purpose of classifying cells into functionally annotated clusters based on gene expression.
There are two sets of notebooks and two sets of data: That from the original 2016 Perturb-Seq paper (PS_2016) and that from the 2022 Genome-Wide Perturb-Seq study (GWPS). They are not dependent upon each other, and you may choose to work with either or both. For each package, please use the notebooks in the order they are listed below.

**Python version:** Python 3.11.5
# Conda Environment:
The *environment.yml* file (probably) contains the necessary packages for the perturb_seq environment used by the notebooks. After downloading it, open a conda console and install it using the following commands:

conda env create -f /path/to/your/environment.yml

conda activate perturb_seq

python -m ipykernel install --user --name=perturb_seq

A list of links to installation documentation may be found in the file perturb_seq_env.txt


# GWPS Package
### Paper and Data locations:
https://www.cell.com/cell/fulltext/S0092-8674(22)00597-9?_returnURL=https%3A%2F%2Flinkinghub.elsevier.com%2Fretrieve%2Fpii%2FS0092867422005979%3Fshowall%3Dtrue  
https://gwps.wi.mit.edu/  
**https://plus.figshare.com/articles/dataset/_Mapping_information-rich_genotype-phenotype_landscapes_with_genome-scale_Perturb-seq_Replogle_et_al_2022_processed_Perturb-seq_datasets/20029387**  

From the bold link, download the datasets you will be working with or select “download all” and place the files in your working directory.

### Notebooks:
Fair warning as these are a mess because the originals were not saved as a fork, and a lot of random experimentation was done since then. I am in the process of cleaning them still but they should provide the core functionality at least.

**WGPS Filtering Notebook**  
This notebook filters and clusters the existing .h5ad files based on their sgRNA infections. It also removes non-targeting cells from the dataset in order to reduce dilution.

**WGPS Clustering Notebook**  
This notebook clusters the filtered .h5ad files based on their sgRNA infections. It also removes non-targeting cells from the dataset in order to reduce dilution. .py version was a script meant to be run on a machine with enough memory to cluster the larger dataset.

**MLP Classifier Notebook**  
This notebook sets up and trains a sklearn.neural_network.MLPClassifier on the data by using wither the targeted genes labels or the annotated leiden clusters as labels, drastically reducing the number of possible classes from the thousands of targeted genes and thereby greatly increasing accuracy. 

**MLP Match Notebook**  
This notebook sets up the trained MLP model for prediction. 

**GLDS Adata Notebook**  
This notebook converts the GLDS data used as a prediction example in the paper into an Anndata object. 




### Auxiliary and Incomplete Notebooks:

**CNN Sandbox Notebook**  
This notebook sets up and trains the Keras CNN, and is a bit of a mess of experimentation.

**CNN Optimizer Notebook**  
A bunch of experimental CNN trials.

**Random Forest Notebook**  
This notebook sets up the trains the random forest model used as a performance baseline in contrast with the MLP and CNN. 

**MLP Sandbox Notebook**  
Other would-be MLP configurations which were not. 

**Analyzinator**  
This notebook creates allows for Auxiliary exploration of the dataset (I think).

**Pathway Sandbox**  
This was an automated attempt at something to with gene set enrichment analysis (probably).

**labels**  
I think I was tring to create labels based on predicitons or something.
