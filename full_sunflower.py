size = get_world_size()
def go():
    for _ in range(size):
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Sunflower)
        move(North)
    while num_items(Items.Power) < 100000:
        if can_harvest():
            harvest()
            plant(Entities.Sunflower)
            while measure() < 15:
                harvest()
                plant(Entities.Sunflower)
        move(North)
for _ in range(max_drones()-1):
    spawn_drone(go)
    move(East)
go()