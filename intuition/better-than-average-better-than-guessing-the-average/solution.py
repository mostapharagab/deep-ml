import numpy as np
def fit_score(actual, predicted):
    # actual, predicted: one number per day
    # return 1 for perfect, 0 for no better than always guessing the average

    actual = np.array(actual)
    predicted = np.array(predicted)
    m = np.mean(actual)
    sst = sum((actual - m)**2)
    ssres = sum((predicted - actual)**2)
    return 1 - ssres/sst