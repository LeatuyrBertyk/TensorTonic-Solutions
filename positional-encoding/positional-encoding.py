import numpy as np
import math

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    pe = np.zeros((seq_len, d_model), dtype=float)

    pos = np.arange(0, seq_len, 1).reshape(-1,1)
    div = np.power(base, np.arange(0, d_model, 2) / d_model)

    pe[:, 0:d_model:2] = np.sin(pos / div)
    pe[:, 1:d_model:2] = np.cos(pos / div[:pe[:, 1:d_model:2].shape[1]])

    return pe