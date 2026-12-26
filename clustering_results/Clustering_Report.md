# Alexandria University — Faculty of Engineering

## Introduction to Artificial Intelligence | Lab 3 – Part A

### Music Genre Classification Using Clustering

#### 1. Objective and dataset

The objective is to classify 1,000 GTZAN music clips from ten equally represented genres using K-Means and DBSCAN implemented from scratch. The filename and length columns are excluded, leaving 57 numerical audio features.

#### 2. Experimental methodology

A two-stage stratified split with random seed 42 partitions the dataset into 700 training, 150 validation and 150 test samples. A median imputer, standard scaler and PCA are fitted exclusively on training samples. PCA components and model hyperparameters are selected by validation accuracy with macro F1 as tie-breaker. Test predictions are generated once after model selection.

#### 3. Algorithms and selected parameters

K-Means alternates nearest-centroid assignment with centroid recomputation. DBSCAN identifies core samples and expands density-connected clusters via a queue. Both clustering algorithms operate without labels; each learned cluster is subsequently named using its majority training genre. Unseen clips use the nearest centroid (K-Means) or nearest training core sample (DBSCAN). DBSCAN noise points are excluded from majority voting. Genre ties use alphabetical order.

| model | PCA components | Variance retained | k | epsilon | min_samples | Clusters |
| --- | --- | --- | --- | --- | --- | --- |
| K-Means | 25 | 91.6% | 40 | — | — | 40 |
| DBSCAN | 25 | 91.6% | — | 3.201 | 3 | 16 |

![Training PCA explained variance](pca_variance.png)

#### 4. Quantitative evaluation

Accuracy, macro precision, macro recall and macro F1 are reported as fractions between zero and one. Confusion matrices show actual genres on rows and predicted genres on columns.

| model | split | accuracy | precision_macro | recall_macro | f1_macro |
| --- | --- | --- | --- | --- | --- |
| K-Means | validation | 0.5200 | 0.5268 | 0.5200 | 0.5179 |
| DBSCAN | validation | 0.4000 | 0.5107 | 0.4000 | 0.3513 |
| K-Means | test | 0.4800 | 0.4575 | 0.4800 | 0.4575 |
| DBSCAN | test | 0.3733 | 0.4734 | 0.3733 | 0.3187 |

![Held-out confusion matrices](confusion_matrices.png)

![Test metric comparison](test_metric_comparison.png)

#### 5. Sample inference

The following are the first ten test clips in the predetermined split order.

| filename | actual_genre | K-Means | DBSCAN |
| --- | --- | --- | --- |
| disco.00005.wav | disco | country | disco |
| pop.00098.wav | pop | pop | pop |
| rock.00065.wav | rock | metal | metal |
| metal.00088.wav | metal | country | metal |
| jazz.00057.wav | jazz | country | disco |
| reggae.00003.wav | reggae | reggae | reggae |
| reggae.00050.wav | reggae | hiphop | pop |
| pop.00048.wav | pop | disco | disco |
| classical.00047.wav | classical | classical | classical |
| hiphop.00047.wav | hiphop | hiphop | pop |

#### 6. Results and discussion

- K-Means achieved 10.67 percentage points higher test accuracy than DBSCAN.
- K-Means macro F1 = 0.4575; DBSCAN macro F1 = 0.3187.
- DBSCAN found 16 clusters and marked 67.6% of training samples as noise.
- DBSCAN retained 175 core training samples; every test sample is assigned using the nearest of these points.
- K-Means assumes compact centroid-based groups, whereas DBSCAN uses density connectivity and can exclude sparse training points. Genre overlap and class mixing inside clusters can limit majority-label classification. The measured comparison by itself does not establish which mechanism caused the observed difference.
- K-Means: strongest observed class recall was classical (93.3%); lowest was rock (0.0%).
- K-Means: a most frequent off-diagonal error was jazz predicted as country (5 clips).
- DBSCAN: strongest observed class recall was classical (100.0%); lowest was rock (0.0%).
- DBSCAN: a most frequent off-diagonal error was blues predicted as metal (10 clips).

K-Means creates compact centroid-based regions while DBSCAN can represent density-connected groups and exclude noise. Both rely on majority labels; softmax instead learns a supervised decision rule. Its measured comparison is outside this clustering-only experiment.

#### 7. Data structures and limitations

NumPy arrays store features, distances, centroids and cluster assignments; dictionaries map clusters to genres; a queue supports DBSCAN expansion; DataFrames store split records and evaluation tables. The pairwise DBSCAN implementation uses quadratic distance storage. PCA may discard useful genre information; the small validation and test partitions and potential artist overlap limit generalization conclusions.

#### 8. Reproducibility

Dataset: features_30_sec.csv. Random seed: 42. The attached validation search, selected settings, partition manifest, individual predictions and metadata document the complete experiment.