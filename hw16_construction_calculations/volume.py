import math

def get_volume_wall(
    wall_lwh: tuple[int, int, int], openings_lwh: tuple[int, int, int], opening_count: int
) -> int:  # объем стены

    return math.prod(wall_lwh) - \
        _get_volume_openings(openings_lwh, opening_count)


def _get_volume_openings(
    openings_lwh: tuple[int, int, int], opening_count: int
) -> int:  # объем дверей или окон

    return math.prod(openings_lwh) * opening_count


def get_volume_brick_with_mortar(
    brick_lwh: tuple[int, int, int], mortar: int
) -> int:  # объем кирпича с раствором  
    length, width, height = brick_lwh
    return (length + mortar) * width * (height + mortar)
# ну или более грубо можно  
    # new_brick_lwh = list(map(lambda x: x+mortar, brick_lwh)) 
    # volume_brick_vith_mortar = math.prod(new_brick_lwh) 
    # return volume_brick_vith_mortar


def get_mortar_volume_m3(
    volume_brick_with_mortar: int, brick_lwh: type, count_brick: int
) -> float:  # объем раствора
    volume_brick_lwh = math.prod(brick_lwh)
    volume_mortar = (volume_brick_with_mortar - volume_brick_lwh) * count_brick

    return volume_mortar / 1_000_000_000
