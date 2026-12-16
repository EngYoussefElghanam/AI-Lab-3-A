# PERSON B — PCA and clustering experiment entry point
# TODO: call load_music_splits from data.py.
# TODO: fit scaler on training only; transform all splits.
# TODO: fit PCA on scaled training only; transform all splits with the same fitted PCA.
# TODO: record PCA components and explained variance; select settings without test leakage.
# TODO: tune K-Means (e.g. cluster count) and DBSCAN (eps, min_samples) on validation.
# TODO: cluster only reduced training features; label clusters afterward using y_train.
# TODO: evaluate selected models once on the held-out test data.
# TODO: save accuracy, macro precision/recall/F1, confusion matrices, settings and sample predictions.
# TODO: compare clustering classifiers and pass final results to A for the joint softmax comparison.
# TODO: provide a reproducible command-line entry point.
