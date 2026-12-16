# Person B — Music preprocessing and clustering write-up

## Shared music data and PCA
- TODO: data source, excluded columns, class distribution, seed, split sizes, IDs verification.
- TODO: explain scaling and training-only PCA, components and explained variance.
- TODO: document data structures and assumptions.

## K-Means
- TODO: algorithm, validation parameter search, selected settings.
- TODO: explain cluster-to-majority-label mapping and nearest-centroid prediction.
- TODO: real sample inference and confusion matrix.

## DBSCAN
- TODO: algorithm, validation parameter search, selected settings.
- TODO: explain mapping, noise/core samples, nearest-core prediction and edge-case policies.
- TODO: real sample inference and confusion matrix.

| Model | Split | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---|---|---|---|---|
| K-Means | Validation | TODO | TODO | TODO | TODO |
| K-Means | Test | TODO | TODO | TODO | TODO |
| DBSCAN | Validation | TODO | TODO | TODO | TODO |
| DBSCAN | Test | TODO | TODO | TODO | TODO |

- TODO: compare both clustering methods and interpret errors.
- TODO: describe assumptions, implementation details and extra work.
