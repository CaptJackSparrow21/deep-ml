import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    i = np.arange(n) [:, None]
    j = np.arange(n) [None, :]

    return (i <= j).astype(float)
