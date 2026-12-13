import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    arr = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    points = np.asarray(points)
    return (arr @ points.T).T
    pass