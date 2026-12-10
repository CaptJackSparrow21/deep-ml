import numpy as np
import math

def cholesky_decomposition(A):
    """
    Perform Cholesky decomposition on a symmetric positive-definite matrix.
    
    Args:
        A: A symmetric positive-definite matrix (2D list or numpy array)
    
    Returns:
        L: Lower triangular matrix such that A = L @ L.T as a 2D list,
           or -1 if decomposition is not possible
    """

    if hasattr(A, "tolist") :
        A = A.tolist()

    a = A

    n = len(a)

    if n == 0 or any(len(row) != n for row in a) :
        return -1

    if any(not math.isfinite(float(x)) for row in a for x in row) :
        return -1

    for i in range(n) :
        for j in range(i) :
            if not math.isclose(a[i][j], a[j][i], rel_tol=1e-9, abs_tol=1e-9) :
                return -1

    l = [[0.0] * n for _ in range(n)]

    for i in range(n) :
        for j in range(i + 1) :
            s = sum(l[i][k] * l[j][k] for k in range(j))

            if i == j :
                val = a[i][i] - s

                if val <= 0 :
                    return -1

                l[i][j] = math.sqrt(val)

            else :
                if l[j][j] == 0 :
                    return -1

                l[i][j] = (a[i][j] - s) / l[j][j]

    return l











