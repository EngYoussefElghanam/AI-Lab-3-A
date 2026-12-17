# Introduction to AI — Lab 3, Part A
Alexandria University • Fall 2026 • Due 17 December 2026

There is one notebook per problem: `problem1_regression.ipynb` (complete) and `problem2_music.ipynb` (softmax complete; empty sections for Person B's PCA, K-Means and DBSCAN).

## Team ownership

| Person | Owns | Deliverables |
|---|---|---|
| A | `problem1_regression.ipynb`, softmax sections of `problem2_music.ipynb` | Four regression variants, softmax, their metrics, sample inference and analysis |
| B | PCA, K-Means and DBSCAN sections of `problem2_music.ipynb` | Scale/PCA, two cluster-based classifiers, validation tuning, metrics, inference and analysis |
| Both | `README.md`, `requirements.txt`, `report/FINAL_REPORT.md`, `results/` | Integration and final report; check all rubric items |

Both must use the same music split (see CONTRACT.md). The notebook makes it following the contract and saves the row IDs to `results/music_split/split_ids.csv`; B should produce the same IDs.

## Folder layout
- data/ — local datasets (not supplied in this starter)
- problem1_regression.ipynb — Problem 1
- problem2_music.ipynb — Problem 2
- results/ — outputs produced after completing experiments
- report/ — final report assembly

## Setup (after cloning)
1. Put the instructor's California housing CSV in data/california_housing.csv (local naming convention).
2. Obtain GTZAN's features_30_sec.csv and place it in data/features_30_sec.csv. No audio or images needed.
3. Use Python 3.12 and install the packages in requirements.txt.
4. Open each notebook from the repository root and choose Run All.
5. Outputs are saved under results/; complete the report.

## Git workflow (suggested)
- Make branches person-a/regression-softmax and person-b/music-clustering.
- B commits the shared data interface first; merge it to main and A pulls it into their branch.
- Keep A and B report sections separate while developing.
- Merge both branches, rerun all models on the agreed split, then assemble the report together.
- Do not commit raw datasets, virtual environments or temporary caches.

## Definition of done
See CHECKLIST.md. Deliver the well-commented completed code and report; the skeleton alone does not satisfy the lab.
