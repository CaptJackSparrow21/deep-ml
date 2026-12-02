import numpy as np
import math
from scipy.special import erf

def GeLU(x: np.ndarray) -> np.ndarray:
    return 0.5 * x * (1 + erf(x / np.sqrt(2)))