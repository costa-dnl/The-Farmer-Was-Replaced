while True:
        for a in range(get_world_size()):
                for b in range(get_world_size()):
                        if can_harvest():
                                harvest()
                        if get_ground_type() != Grounds.Grassland:
                                till()
                move(North)
        move(East)