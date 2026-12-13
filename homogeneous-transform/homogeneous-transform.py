import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    T, points = np.asarray(T), np.asarray(points)
    if np.ndim(points) == 1:
        points_t = np.append(points, 1)
        return (T @ points_t.T).T[:-1]
    
    points_t = np.hstack((points, np.ones((points.shape[0], 1))))
    return (T @ points_t.T).T[:, :-1]
    pass