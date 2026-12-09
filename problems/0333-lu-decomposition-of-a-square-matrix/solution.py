import numpy as np

def lu_decomposition(A: list) -> tuple:
    """
    Perform LU decomposition on a square matrix using Doolittle's method.
    
    Args:
        A: Square matrix as a list of lists
    
    Returns:
        tuple: (L, U) where L is lower triangular with 1s on diagonal,
               U is upper triangular, and A = L @ U
    """
    a = np.array(A, dtype = float)
    n = len(a)

    l = np.eye(n)
    u = np.zeros((n, n))

    for i in range(n) :
        for j in range(i, n) :
            total = 0

            for k in range(i) :
                total += l[i, k] * u[k, j]

            u[i, j] = a[i, j] - total

        for j in range(i + 1, n) :
            total = 0

            for k in range(i) :
                total += l[j, k] * u[k, i]

            l[j, i] = (a[j, i] - total) / u[i, i]

    return l, u













