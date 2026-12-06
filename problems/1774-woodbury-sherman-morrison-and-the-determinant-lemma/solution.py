import numpy as np

def woodbury_solve(sigma_diag, X, B):
    sigma_inv_X = X / sigma_diag[:, None]

    if B.ndim == 1 :
        sigma_inv_B = B / sigma_diag
    else :
        sigma_inv_B = B / sigma_diag[:, None]

    middle = np.eye(X.shape[1]) + X.T @ sigma_inv_X

    return sigma_inv_B - sigma_inv_X @ np.linalg.solve(middle, X.T @ sigma_inv_B)

def sherman_morrison(A_inv, u, v):
    A_inv_u = A_inv @ u
    v_A_inv = v @ A_inv

    denominator = 1 + v @ A_inv_u

    if np.isclose(denominator, 0.0) :
        raise ValueError("Updated matrix is singular")

    return A_inv - np.outer(A_inv_u, v_A_inv / denominator)

def logdet_rank_one_update(logdet_A, A_inv, u, v):
    factor = 1 + v @ A_inv @ u 

    if factor <= 0 :
        raise ValueError("Updated determinant is not Positive")

    return float(logdet_A + np.log(factor))











