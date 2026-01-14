import util

util.spawn_drone_water()

queue = set()
clone = set()

def plant_all():
    c = False

    if queue:
        util.ERROR()

    util.go_to(0, 0)

    for a in range(2):
        for b in range(get_world_size() * get_world_size()):
            x, y = get_pos_x(), get_pos_y()
            pos = (x, y)

            if can_harvest() and get_entity_type() != Entities.Pumpkin:
                harvest()

            if get_ground_type() != Grounds.Soil:
                till()

            if plant(Entities.Pumpkin):
                if c:
                    queue.add(pos)
            util.next_area()

        c = True


def dist(a, b):
    size = get_world_size()
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    dx = min(dx, size - dx)
    dy = min(dy, size - dy)
    return dx + dy


def nearest(current, pending):
    best = None
    best_d = 9999

    for p in pending:
        d = dist(current, p)
        if d < best_d:
            best = p
            best_d = d

    return best


plant_all()

while True:
    #
    if not queue:
        queue = set(clone)
        clone = set()

        if not queue:
            if not plant(Entities.Pumpkin):
                if can_harvest():
                    util.go_to(0, 0)
                    harvest()
                    plant_all()

    if not queue:
        continue

    target = nearest((get_pos_x(), get_pos_y()), queue)
    queue.remove(target)

    util.go_to(target[0], target[1])

    if plant(Entities.Pumpkin):
        clone.add(target)
