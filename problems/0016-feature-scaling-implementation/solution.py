import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here


    N,D = data.shape

    standardized_data, normalized_data = data.astype('float').T.copy(), data.astype('float').T.copy()
    

    for idx,row in enumerate(normalized_data):
        mn = np.min(row)
        mx = np.max(row)
        norm = mx - mn
        if norm ==0:
            row = np.zeros(N)
        else:
            row = (row - mn)/norm
        normalized_data[idx,:] = row
    for idx,row in enumerate(standardized_data):
        m = np.mean(row)
        std = np.std(row)

        if std == 0:
            row = np.zeros(N)
        else:
            row = (row - m)/std
        standardized_data[idx,:] = row


    standardized_data,normalized_data = standardized_data.T, normalized_data.T


    return standardized_data, normalized_data