from ascicle import Polygon, Scene


def make_path(x, y, scale=1, layer=0):
    far_bends = [(0, 0, 0.5), (-3, 1.5, 1), (-7, 3.5, 2), (-9, 6, 3.5), (-7, 9, 5.5), (0, 12, 8)]
    near_bends = [(8, 15, 11), (12, 18, 14), (11, 22, 19), (3, 27, 26), (-10, 33, 34), (-26, 40, 44)]
    bends = far_bends + near_bends
    left_edge = [(middle - width / 2, down) for middle, down, width in bends]
    right_edge = [(middle + width / 2, down) for middle, down, width in bends]
    return Polygon(
        left_edge + right_edge[::-1],
        x=x,
        y=y,
        scale=scale,
        layer=layer,
        colour=[137],
        flat=True,
        brightness=0.72,
        letters="-=~=+",
        grain=0.5,
    )


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_path(x=0, y=50))
    scene.play()
