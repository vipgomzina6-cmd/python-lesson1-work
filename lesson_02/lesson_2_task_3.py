import math


def square(side):
    area = side * side
    if not isinstance(side, int):
        return math.ceil(area)
    return area


side_int = 5
result_int = square(side_int)
print(f"сторона {side_int}: площадь {result_int}")

side_float = 4.2
result_float = square(side_float)
print(f"сторона {side_float}: площадь {result_float}")
