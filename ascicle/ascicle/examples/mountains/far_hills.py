from ascicle import Group, Scene
from ridges import add_with_reflection, make_rough_line

FAR_HILLS = {"letters": ".,:;/", "grain": 0.6}


def make_far_hills(y):
    hills = Group(y=y)
    left_corners = [(-150, 8), (-115, 20), (-88, 10), (-66, 24), (-30, 10)]
    right_corners = [(30, 8), (58, 22), (84, 11), (112, 21), (150, 8)]
    ridge = make_rough_line(left_corners + right_corners)
    hill_line = [(-150, 0), *ridge, (150, 0)]
    add_with_reflection(hills, hill_line, colour=["midnight blue", "haze"], brightness=0.5, outline="haze", **FAR_HILLS)
    return hills


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_far_hills(y=60))
    scene.play()
