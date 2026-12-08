import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    a = np.array(A, dtype = float)
    b = np.array(b, dtype = float)
    n = len(b)

    for i in range(n) :
        pivot = i + np.argmax(np.abs(a[i:, i]))
        
        a[[i, pivot]] = a[[pivot, i]]
        b[[i, pivot]] = b[[pivot, i]]

        if abs(a[i, i]) < 1e-12 :
            raise ValueError("Singular Matrix")

        for j in range(i + 1, n) :
            factor = a[j, i] / a[i, i]
            a[j, i:] -= factor * a[i, i:]
            b[j] -= factor * b[i]

    x = np.zeros(n)

    for i in range(n-1, -1, -1) :
            x[i] = (b[i] - np.dot(a[i, i+1:], x[i+1: ])) / a[i, i]

    return x.tolist()








