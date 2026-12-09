def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip

    kilos = len(speeds)
    speed_inv = sum([1.0/x for x in speeds])
    return kilos/speed_inv


    pass
