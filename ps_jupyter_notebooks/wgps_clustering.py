#!/usr/bin/env python
# coding: utf-8

# # WGPS Clustering

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#import seaborn as sns
import scanpy as sc
import os

import h5py

from sklearn.impute import SimpleImputer
from sklearn.decomposition import PCA
from sklearn.pipeline import Pipeline
import concurrent.futures
from sklearn.decomposition import FastICA

#from sklearn.decomposition import IncrementalPCA


# ## Configuration Variables
# Set these to match the location of your data directory and specifications of your computer.

# In[2]:


filepath = "E:\Perturb_Seq_Work\Genome_Scale_PS\processed_SC_and_psuedobulk_data" # Adjust this to reflect your data directory.
os.chdir(filepath)
#get_ipython().run_line_magic('pwd', '')


# In[3]:


num_threads = 16  # Adjust this value based on the number of available processor cores.


# ## Multithreading Functionality

# In[4]:


# Establish Multithreating Functionality

import concurrent.futures
from functools import wraps

# Define the multithreaded decorator
def multithreaded(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
            return executor.submit(func, *args, **kwargs).result()
    return wrapper


# ## Load Data
# Uncomment only the dataset or sets you intend to use. The list system enables sequential automated processing.

# In[5]:


# adata_k562_ENSC01 = sc.read_h5ad('K562_essential_normalized_singlecell_01.h5ad')

adata_k562_gwpsNSC01 = sc.read_h5ad('K562_gwps_normalized_singlecell_01.h5ad')

#adata_rpe1_NSC01 = sc.read_h5ad('rpe1_normalized_singlecell_01.h5ad')


# #### Prime Data

# In[6]:


target_list = [
    
#  (adata_k562_ENSC01, 'K562_essential_normalized_singlecell_01'),
   (adata_k562_gwpsNSC01, 'K562_gwps_normalized_singlecell_01'),
#  (adata_rpe1_NSC01, 'rpe1_normalized_singlecell_01')
    
]


# ## Filter and Pre-Process Data

# In[8]:


@multithreaded
def PreProcessinate(targets):
    for i, (target, target_name) in enumerate(targets):
        # Load the data into memory if it is backed
        if isinstance(target.X, h5py.Dataset):
            target = target.to_memory()
        
        # Basic filtering
        sc.pp.filter_cells(target, min_genes=200)
        sc.pp.filter_genes(target, min_cells=3)

        
        # Find rows with 'non-targeting' in the 'gene_id' observation column
        non_targeting_rows = target.obs[target.obs['gene_id'] == 'non-targeting']
        
        # Delete the rows with 'non-targeting'
        target = target[~target.obs.index.isin(non_targeting_rows.index)]
        
        # Save the updated data back to memory-mapped format
        targets[i] = (target, target_name)  # Update the target within the target_list
        target.write("mod_" + target_name + ".h5ad", as_dense=["X"])  # Pass as_dense as a list with a single string value
        
    return targets


# In[9]:



# In[9]:


PreProcessinate(target_list)


# In[5]:


#adata_k562_ENSC01 = sc.read_h5ad('mod_K562_essential_normalized_singlecell_01.h5ad')

adata_k562_gwpsNSC01= sc.read_h5ad('mod_K562_gwps_normalized_singlecell_01.h5ad')

#adata_rpe1_NSC01 = sc.read_h5ad('mod_rpe1_normalized_singlecell_01.h5ad')





# ## Leiden Clustering

# In[7]:


#ran current essential model
@multithreaded
def LeidenClustinate(targets):
    def preprocess_input(X):
        # Check for infinity or extremely large values
        mask_inf = np.isinf(X)
        mask_large = np.abs(X) > np.finfo(np.float64).max
        X[mask_inf] = np.nan
        X[mask_large] = np.nan

        # Convert data type to float64
        X = X.astype(np.float64)

        return X

    chunk_size = 500  # Adjust this value based on available memory and data size

    for target, target_name in targets:
        num_chunks = int(np.ceil(target.X.shape[0] / chunk_size))

        for i in range(num_chunks):
            start_idx = i * chunk_size
            end_idx = min((i + 1) * chunk_size, target.X.shape[0])
            
            # Create a boolean mask for this chunk
            mask = np.zeros(target.X.shape[0], dtype=bool)
            mask[start_idx:end_idx] = True
            
            # Make a copy of the data in this chunk
            chunk_data = target.X[mask].copy()
            
            # Preprocess the chunk
            chunk_data = preprocess_input(chunk_data)
            
            # Update the original data with the preprocessed chunk
            target.X[mask] = chunk_data

        # # Explicitly set the data type to float16 to ensure it remains as 16-bit
        # target.X = target.X.astype(np.float16)      
            
        pipeline = Pipeline([
            ('imputer', SimpleImputer(strategy='mean')),
            ('pca', PCA(n_components=len(target.var)))  # Update the number of components
        ])

        # Apply the pipeline to the target data
        target.X = pipeline.fit_transform(target.X)
        sc.pp.neighbors(target, n_neighbors=10, n_pcs=40)
        sc.tl.umap(target)
        sc.tl.leiden(target)
        
        
        # Save the updated data back to memory-mapped format
        target.write("mod_" + target_name + ".h5ad")
        
    return targets


# In[8]:


LeidenClustinate(target_list)


# In[ ]:


@multithreaded
def LeidenCartogrinate(targets):
    for target, target_name in targets:
  


        sc.pl.umap(target, color='leiden', title=target_name + ' Leiden Clustering', frameon=True, save=target_name + '_leiden.png')


# In[24]:


LeidenCartogrinate(target_list)



