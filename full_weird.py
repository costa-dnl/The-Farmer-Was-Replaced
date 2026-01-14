import util

while True:
    if num_items(Items.Fertilizer):
        use_item(Items.Fertilizer)

    if can_harvest():
        harvest()
    
    if util.is_even(get_pos_x() - get_pos_y()):
        plant(Entities.Tree)
    else:
        plant(Entities.Bush)
    
    util.next_area()