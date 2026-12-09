def update(average, count, new_value):
    # average: the average so far, over `count` values (both 0 at the start)
    # count: how many values that average was over (0 at the start)
    # new_value: the value that just arrived
    # return the new average, without keeping the old values
    nw_count = count + 1
    old_sum = average * count
    nw_sum = old_sum + new_value
    return nw_sum / nw_count
    pass
