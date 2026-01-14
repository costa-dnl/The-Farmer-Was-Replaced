import util

while True:
    if can_harvest():
        harvest()

    if get_pos_x() in (0, 1, 2):
        if get_ground_type() != Grounds.Grassland:
            till()

    elif get_pos_x() in (3, 4, 5):
        util.plant_wood()
    
        util.set_water()
    util.next_area()