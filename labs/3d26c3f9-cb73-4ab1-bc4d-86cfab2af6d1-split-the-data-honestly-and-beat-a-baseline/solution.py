# --- cell 1 ---
import numpy as np


def split_and_baseline(X, y, train_frac, val_frac, test_frac, seed):
    """Split rows into train/val/test folds, fit something on the training fold, predict the test fold.

    Returns
    -------
    test_predictions : np.ndarray, shape (len(test_idx),)
    train_idx, val_idx, test_idx : 1-D integer arrays forming a partition of range(len(y))
    """
    N,D = X.shape
    train_end = int(N * train_frac)
    validation_end = train_end + int(N*val_frac)
    test_end = N
    train_idx = np.arange(train_end)
    val_idx = np.arange(train_end,validation_end)
    test_idx = np.arange(validation_end,N)
    
    baseline = np.mean(y[train_idx])
    test_predictions = np.full(len(test_idx), baseline)
    return test_predictions,train_idx,val_idx,test_idx