import numpy as np
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    m = np.mean(class_scores)
    n = len(class_scores)
    std = np.sqrt(sum([(x-m)**2 for x in class_scores])/n)

    return (score-m)/std
    pass
