def next_area():
    max = get_world_size() - 1

    if max == get_pos_y():
        move(East)
  
    move(North)


def provius_area():
    if not get_pos_y():
        move(West)
    
    move(South)

def best_direction(current, target):
    delta = target - current
    direct = abs(delta)
    wrap = get_world_size() - direct
    dir = delta > 0

    if direct <= wrap:
        if dir:
            return 1
        else:
            return -1
    else:
        if dir:
            return -1
        else:
            return 1
        
def go_to(x, y):
    size = get_world_size() - 1
    if x > size or y > size:
        print('[util#go_to]: (L: ', size, ', X: ', x, ', Y: ', y, ')')
        return

    while True:
        cx, cy = get_pos_x(), get_pos_y()

        if cx == x and cy == y:
            return
        
        if cx != x:
            dx = best_direction(cx, x)
            if dx == 1:
                move(East)
            else:
                move(West)

        if cy != y:
            dy = best_direction(cy, y)
            if dy == 1:
                move(North)
            else:
                move(South)

def is_even(n):
    return n % 2 == 0

def plant_wood():
    if is_even(get_pos_x() - get_pos_y()):
        plant(Entities.Tree)
    else:
        plant(Entities.Bush)

def set_water():
    if num_items(Items.Water) and get_water() < 0.25:
        use_item(Items.Water, 3)

def ERROR():
    c = 0
    while True:
        c += 1
        print(c)

def spawn_drone_water():
    f = False
    def _w():
        change_hat(Hats.Brown_Hat)
        while True:
            if get_water() < 0.75 and num_items(Items.Water):
                use_item(Items.Water, 4)
            next_area()

    spawn_drone(_w)