import numpy as np

def batch_norm_forward(x: list, gamma: list, beta: list, eps: float = 1e-5) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x = np.array(x, dtype=np.float64)

    axes = tuple(i for i in range(x.ndim) if i != 1)
    
    param_shape = [1] * x.ndim
    param_shape[1] = -1
    
    gamma = np.array(gamma, dtype=np.float64).reshape(param_shape)
    beta = np.array(beta, dtype=np.float64).reshape(param_shape)

    mu = x.mean(axis=axes, keepdims=True)
    sigma_square = x.var(axis=axes, keepdims=True)

    x_hat = (x - mu) / np.sqrt(sigma_square + eps)
    y = gamma * x_hat + beta

    return y