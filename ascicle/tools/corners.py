from functools import lru_cache


def find_box_corners(width, height):
    right, bottom = width / 2, height / 2
    return [(-right, -bottom), (right, -bottom), (right, bottom), (-right, bottom)]


@lru_cache(maxsize=1000)
def find_polygon_size(points):
    widest = max(abs(x) for x, y in points)
    highest = max(abs(y) for x, y in points)
    return widest * 2, highest * 2


def is_inside(points, x, y):
    edges_to_the_right = [edge for edge in find_edges(tuple(points), y) if edge > x]
    return len(edges_to_the_right) % 2 == 1


@lru_cache(maxsize=1000)
def find_edges(points, y):
    corners = list(points)
    next_corners = corners[1:] + corners[:1]
    edges = []
    for (start_x, start_y), (end_x, end_y) in zip(corners, next_corners):
        is_at_this_height = (start_y > y) != (end_y > y)
        if is_at_this_height:
            edges.append(start_x + (end_x - start_x) * (y - start_y) / (end_y - start_y))
    return sorted(edges)
