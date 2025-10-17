# normalize_utils.py
import numpy as np

def min_max_scale(X):
    """
    Scale the input array to the range [0, 1].

    Parameters
    ----------
    X : array-like
        The input data.

    Returns
    -------
    scaled : ndarray
        Scaled array where each feature lies between 0 and 1.
    """
    X = np.asarray(X, dtype=float)
    min_val = np.min(X)
    max_val = np.max(X)
    return (X - min_val) / (max_val - min_val)
