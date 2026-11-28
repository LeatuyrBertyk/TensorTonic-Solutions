import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    points = np.array(points).reshape(-1, 3)
    T = np.array(T).reshape(4, 4)
    p_h = np.concatenate((points, np.ones((points.shape[0], 1))), axis=1).T

    res = (T @ p_h)[0:3].T

    if points.shape[0] == 1:
        return res[0]
    return res