import numpy as np
import math

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    pe = np.zeros((seq_len, d_model), dtype=np.float64)

    for pos in range(seq_len):
        for j in range(d_model):
            if j % 2 == 0:
                pe[pos][j] = np.sin(pos / (base**(j / d_model)))
            else:
                pe[pos][j] = np.cos(pos / (base**((j-1) / d_model)))

    return pe