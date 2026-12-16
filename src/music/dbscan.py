# PERSON B — DBSCAN as a classifier
# TODO: receive already PCA-transformed training features; do not use labels in clustering.
# TODO: fit DBSCAN with configurable eps and min_samples.
# TODO: after clustering, map each non-noise cluster to majority label of ALL its assigned
#       training samples (not just core samples).
# TODO: retain core training coordinates and their cluster assignments.
# TODO: for new PCA samples find nearest core training sample, predict its cluster's genre.
# TODO: do not refit DBSCAN on validation/test or treat noise as a genuine genre.
# TODO: document majority ties and noise/no-core policy; reject all-noise settings during tuning
#       or document another justified fallback.
# TODO: expose training and prediction interfaces usable by run_clustering.py.
