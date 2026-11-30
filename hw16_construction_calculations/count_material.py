# count_material

import math


def get_count_brick(volume_wall: int, volume_brick_wich_mortar: int) -> int:
    
    return math.ceil(
        volume_wall / volume_brick_wich_mortar
    )  # округляем, половину кирпича никто не будет покупать
