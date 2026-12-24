import numpy as np

def flip(a: np.ndarray) -> np.ndarray:
    """Reverse 1-D array a without slicing a[::-1]."""
    #n = len(a)
    n = a.shape[0]
    indices = np.arange(n)
    return a[n - 1 - indices]
