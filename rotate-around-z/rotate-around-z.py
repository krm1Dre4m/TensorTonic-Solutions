import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    cosine = np.cos(theta)
    sine = np.sin(theta)
    
    arr = np.array([
        [cosine, -sine, 0],
        [sine, cosine, 0],
        [0, 0, 1]
    ])
    
    points = np.asarray(points)
    return (arr @ points.T).T
    pass