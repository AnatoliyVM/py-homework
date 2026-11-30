from count_material import get_count_brick
from volume import get_volume_brick_with_mortar, get_volume_wall, get_mortar_volume_m3

# такие вещи как подрезка и бой кирпичей вынесены за пределы программы т.к. нет данных сколько это в процентах 5% или 10%
brick_lwh = (250, 120, 65)  # размеры (мм) кирпич
mortar = 10  # толщина слоя (мм)
wall_lwh = (10_000, 510, 3_000)  # размер стены (мм)
opening_count = 0  # количество доп.проемов (окна или двери)
openings_lwh = (0, 0, 0)  # размеры (мм)

volume_brick_with_mortar = get_volume_brick_with_mortar(brick_lwh, mortar)
volume_wall = get_volume_wall(wall_lwh, openings_lwh, opening_count)
count_brick = get_count_brick(volume_wall, volume_brick_with_mortar)
value_mortar = get_mortar_volume_m3(volume_brick_with_mortar, brick_lwh, count_brick)

print(count_brick)
print(round(value_mortar, 2))
