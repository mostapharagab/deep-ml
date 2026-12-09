import numpy as np
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)

    m = np.mean(values)

    n = len(values)
    var = sum([(x-m)**2 for x in values]) / n

    return np.sqrt(var)
    
    pass
