# PERSON A — Linear regression variants
# TODO: establish a consistent prediction interface for all four variants.
# TODO: implement the linear hypothesis, residual loss and relevant gradients.
# TODO: implement full-batch gradient updates with optional L1 penalty (lambda).
# TODO: implement per-sample stochastic gradient updates with optional L1 penalty.
# TODO: handle the L1 subgradient at zero and document intercept regularization policy.
# TODO: use reproducible initialization/shuffling and appropriate learning rate/epochs.
# TODO: track convergence and permit prediction using learned parameters.
# TODO: check that L1 strength zero matches the unregularized objective.
# NOTE: an off-the-shelf solver using a different optimizer alone does not demonstrate
#       the required batch-versus-stochastic comparison.
