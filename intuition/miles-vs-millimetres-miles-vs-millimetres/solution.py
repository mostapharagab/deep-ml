import numpy as np

def rescale(known, listings):
    # known: the houses on the books, one row each: [price, rooms, km to the station] (a numpy array)
    # listings: this week's new listings, the same three columns (a numpy array)
    # return known, listings: both tables, rescaled so every column counts fairly

    prices = known[:,0]
    std = np.std(prices)
    m = np.mean(prices)

    prices = (prices - m)/std

    known[:,0] = prices
    listings[:,0] = (listings[:,0]-m)/std
    return known,listings  
    pass
