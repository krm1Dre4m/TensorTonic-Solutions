import numpy as np

def knn_distance(X_train: list, X_test: list, k: int) -> np.ndarray:
    X_train, X_test = np.asarray(X_train), np.asarray(X_test)
    
    if X_train.ndim == 1:
        X_train = X_train.reshape(-1, 1)
    if X_test.ndim == 1:
        X_test = X_test.reshape(-1, 1)

    distances = np.linalg.norm(X_test[:, None, :] - X_train[None, :, :], axis = 2)
    
    sorted_indices = np.argsort(distances, axis = 1)
    
    num_train = X_train.shape[0]
    
    if k <= num_train:
        return sorted_indices[:, :k]
    
    num_test = X_test.shape[0]
    padded = np.full((num_test, k), -1, dtype = int)
    padded[:, :num_train] = sorted_indices
    return padded
