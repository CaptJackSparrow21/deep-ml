import numpy as np

def adagrad_optimizer(parameter, grad, G, learning_rate=0.01, epsilon=1e-8):
    """
    Update parameters using the Adagrad optimizer.
    Adapts the learning rate for each parameter based on the historical gradients.
    Args:
        parameter: Current parameter value
        grad: Current gradient
        G: Accumulated squared gradients
        learning_rate: Learning rate (default=0.01)
        epsilon: Small constant for numerical stability (default=1e-8)
    Returns:
        tuple: (updated_parameter, updated_G)
    """

    if not np.isfinite(learning_rate) or learning_rate <= 0 :
        raise ValueError("Invalid learning rate")

    if not np.isfinite(epsilon) or epsilon <= 0 :
        raise ValueError("Invalid epsilon")

    try :
        parameter = np.asarray(parameter, dtype = float)
        grad = np.asarray(grad, dtype = float)
        G = np.asarray(G, dtype = float)
    except (TypeError, ValueError) :
        raise ValueError("Inputs must be numeric")

    if parameter.shape != grad.shape or grad.shape != G.shape :
        raise ValueError("Input shape must be match")

    if not (np.all(np.isfinite(parameter)) and np.all(np.isfinite(grad)) and np.all(np.isfinite(G))) :
        raise ValueError("Inputs must be finite")

    if np.any(G < 0) :
        raise ValueError("G must be non-negative")

    G_new = G + grad ** 2

    parameter_new = parameter - (learning_rate * grad / (np.sqrt(G_new) + epsilon))

    return np.round(parameter_new, 5), np.round(G_new, 5)





















