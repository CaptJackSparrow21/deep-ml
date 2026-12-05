import numpy as np

def partitioned_inverse(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    H_inv = np.linalg.inv(H)
    S = E - F @ H_inv @ G
    S_inv = np.linalg.inv(S)

    top_left = S_inv
    top_right = -S_inv @ F @ H_inv
    bottom_left = -H_inv @ G @ S_inv
    bottom_right = H_inv + H_inv @ G @ S_inv @ F @ H_inv

    return np.block([
        [top_left, top_right],
        [bottom_left, bottom_right]
    ])

def block_slogdet(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    S = E - F @ np.linalg.solve(H, G)

    sign_s, log_s = np.linalg.slogdet(S)
    sign_h, log_h = np.linalg.slogdet(H)

    return sign_s * sign_h, log_s + log_h

def bordered_inverse(A_inv, b, c):
    b = np.asarray(b).reshape(-1, 1)

    v = A_inv @ b
    s = c - (b.T @ v).item()

    if abs(s) < 1e-12 :
        raise ValueError("Matrix is singular")

    top_left = A_inv + (v @ v.T) / s 
    top_right = -v / s 
    bottom_left = -v.T / s 
    bottom_right = np.array([[1.0 / s]])

    return np.block([
        [top_left, top_right],
        [bottom_left, bottom_right]
    ])







