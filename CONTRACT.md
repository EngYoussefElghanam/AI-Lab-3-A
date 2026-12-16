# Team integration contract

## Shared requirements
- Seed: 42; 70% train / 15% validation / 15% test, disjoint sets.
- Tune model/optimizer choices using validation data; use the test set for the final selected settings, not tuning.
- Fit any learned preprocessing only on training data; apply the same fitted transformation to validation/test.
- Record seed, sizes, selected settings, preprocessing, metric definitions and any assumptions.

## Housing (A)
Use the supplied dataset's actual header spelling, document any mapping, and predict median house value. Use all listed predictors unless a justified decision is documented. Preserve original target units in reported predictions and MSE (USD squared) if target scaling is used. Inspect missing/non-numeric data and document handling.

## Music (B provides; A consumes)
Agreed interface in src/music/data.py: a loader named load_music_splits accepting a CSV path (default data/features_30_sec.csv) and returning a single named mapping or structured object with these fields:

| Field | Meaning |
|---|---|
| X_train, X_val, X_test | Raw numeric feature matrices, same 57 features and order |
| y_train, y_val, y_test | Corresponding genre labels (strings or one consistent documented encoding) |
| train_ids, val_ids, test_ids | Stable original row IDs, for split verification |
| feature_names | Ordered feature names |
| class_names | Stable ordered genre names for all confusion matrices |

No implementations are provided. Both students agree on the return type before writing code; changing it requires informing the other person. Drop filename and length from features; do not include the label or row IDs as features. Use class-stratified random splitting in both stages with seed 42; if there are 1,000 balanced rows, expected sizes are 700/150/150. Persist or record split IDs so all three music classifiers can be verified to use identical rows.

## Preprocessing
A: independently fit a suitable scaler on music training features for softmax, then transform val/test (document chosen scaling).
B: fit scaler on music training features only and fit PCA on scaled training data only; transform val/test. Record selected number of components and explained variance.

## Metrics and result outputs
Regression: report MSE and R² for each of the four variants; compare validation and final test results.
Music: accuracy, precision, recall, F-score and confusion matrix for Softmax, K-Means classifier and DBSCAN classifier. Use macro precision/recall/F1 as the agreed primary averaging convention; optionally include per-class or weighted results. Document the zero-division policy and use the same class order and held-out test rows for all three.

Expected output locations (agree file formats before implementation):
- results/regression/ — metrics, chosen settings, sample predictions; optional convergence plots.
- results/softmax/ — metrics, confusion matrix, sample predictions.
- results/clustering/ — validation tuning results, final metrics, confusion matrices, sample predictions.
- results/music_split/ — split IDs and counts.
No fake results or placeholders should be presented as measured outcomes.
