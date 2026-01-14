import util

while True:
    if can_harvest():
        harvest()

    if get_ground_type() != Grounds.Soil:
        till()

    plant(Entities.Carrot)

    util.next_area()