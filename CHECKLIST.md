# Lab completion checklist

## Person A — regression
- [x] Load housing CSV; identify target and predictors, inspect/handle missing values.
- [x] Random 70/15/15 split, seed 42; verify no overlap.
- [x] Implement linear regression with batch gradient optimization, no L1.
- [x] Implement linear regression with batch gradient optimization, with L1.
- [x] Implement linear regression with stochastic gradient optimization, no L1.
- [x] Implement linear regression with stochastic gradient optimization, with L1.
- [x] Tune/document learning rate, epochs and L1 strength using validation.
- [x] Report MSE and R² for all four variants; compare convergence/accuracy as appropriate.
- [x] Include real sample inference and results commentary.

## Person A — softmax
- [ ] Use B's exact shared split (notebook follows the contract; confirm B gets the same IDs).
- [x] Train softmax regression, select settings on validation, evaluate final model.
- [x] Report accuracy, precision, recall, F1 and confusion matrix using shared conventions.
- [x] Include sample inference and comments.

## Person B — shared music data and clustering
- [ ] Load only features_30_sec.csv; remove filename and length; separate label.
- [ ] Create stratified 70/15/15 split with seed 42; verify all model splits match.
- [ ] Fit scaler and PCA on training only; transform training, validation, testing.
- [ ] K-Means: cluster reduced training data without labels; assign majority training label per cluster.
- [ ] K-Means inference: nearest learned centroid, then cluster label.
- [ ] DBSCAN: cluster reduced training data without labels; assign majority training label per non-noise cluster.
- [ ] DBSCAN inference: use cluster of nearest core training sample, then its majority label.
- [ ] Explicitly handle noise, no-core configurations and any majority-label ties; explain policies.
- [ ] Tune each clustering algorithm on validation; final test evaluation once per selected model.
- [ ] Report accuracy, precision, recall, F1 and confusion matrix for both; compare and comment.
- [ ] Include real sample inference for both clustering classifiers.

## Both — delivery
- [ ] All code is well commented, reproducible and has no unfinished TODOs.
- [ ] Tests verify splits, data leakage safeguards, prediction and metrics; actually run them.
- [ ] All three music classifiers use the same exact dataset split/class order; compare classification vs clustering.
- [ ] Report includes all seven model variants, real sample inference for each, metric tables and comments.
- [ ] Report explains algorithms, data structures (if any), assumptions, implementation details and any extra work.
- [ ] Complete and proofread final report; keep final code and report ready for submission.
