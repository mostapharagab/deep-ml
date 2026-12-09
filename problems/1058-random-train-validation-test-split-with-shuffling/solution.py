import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    """
    Randomly split a dataset into train, validation, and test subsets.
    """
    # Your code here
    N,D = data.shape
    indices = np.random.default_rng(seed).permutation(N)
    data = data[indices]

    train_end = int(N * train_frac)
    validation_end = int(train_end+N*validation_frac)

    train = data[:train_end,:]
    validation = data[train_end:validation_end,:]
    test = data[validation_end:,:]
    return train,validation,test
    