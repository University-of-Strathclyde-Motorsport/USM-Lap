"""Function for calculating the motion of connected points."""

import math

from usmlap.datatypes.vec3 import Vec3


def trilaterate(
    point1: tuple[Vec3, float],
    point2: tuple[Vec3, float],
    point3: tuple[Vec3, float],
    choose_positive: bool,
) -> Vec3:
    """Find the position of a point, given three other points and distances.

    https://en.wikipedia.org/wiki/True-range_multilateration
    https://stackoverflow.com/questions/1406375/finding-intersection-points-between-3-spheres
    """
    (c1, r1) = point1
    (c2, r2) = point2
    (c3, r3) = point3

    v_12 = c2 - c1
    v_13 = c3 - c1

    unit_x = v_12.unit()
    v_x = unit_x.dot(v_13)

    vector_c = v_13 - (unit_x * v_x)

    unit_y = vector_c.unit()
    v_y = unit_y.dot(v_13)

    unit_z = unit_x.cross(unit_y)

    d = v_12.norm()
    x = (r1**2 - r2**2 + d**2) / (2 * d)
    y = (r1**2 - r3**2 - 2 * v_x * x + v_x**2 + v_y**2) / (2 * v_y)
    z = math.sqrt(r1**2 - x**2 - y**2)

    if choose_positive:
        p = c1 + (unit_x * x) + (unit_y * y) + (unit_z * z)
    else:
        p = c1 + (unit_x * x) + (unit_y * y) - (unit_z * z)  # Note -ve z

    return p

def move_suspension_point()