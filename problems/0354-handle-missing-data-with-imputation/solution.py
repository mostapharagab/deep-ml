
import numpy as np

def impute_missing_data(data: np.ndarray, strategy: str = 'mean') -> np.ndarray:

    def get_mode(arr):
        vals, counts = np.unique(arr, return_counts=True)
        return vals[np.argmax(counts)]

    N, D = data.shape

    for idx, row in enumerate(data.T):

        valid = row[~np.isnan(row)]

        if len(valid) == 0:
            continue

        if strategy == 'median':
            m = np.median(valid)

        elif strategy == 'mode':
            m = get_mode(valid)

        else:
            m = np.mean(valid)

        indices = np.isnan(row)
        data[indices, idx] = m

    return data
