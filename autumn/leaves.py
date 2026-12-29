import random

from ascicle import Scene, Sprite

FRESH_COLOURS = [["yellow"], [214], [208], ["orange"], [160]]
LEAF_POSES = [("*", "d@\n@P"), ("&", "@b\nY@"), ("~", "d@b\n   "), ("%", "@,\n@P")]


def add_falling_leaves(scene, x, y, width, height, ground_y):
    for _ in range(60):
        leaf = make_leaf(x, y, FRESH_COLOURS, layer=3)
        leaf.crown = (x, y, width, height)
        leaf.ground_y = ground_y + random.uniform(-6, 9)
        return_to_the_crown(leaf)
        leaf.y = random.uniform(y, leaf.ground_y)
        leaf.every_frame(return_after_a_rest)
        scene.add(leaf)


def make_leaf(x, y, colours, layer=0):
    pose, colour = random.choice(LEAF_POSES), random.choice(colours)
    leaf = Sprite(*pose, x=x, y=y, height=2, colour=colour, flat=True, layer=layer)
    leaf.ground_y = y
    leaf.drift = random.uniform(1, 9)
    leaf.seconds_to_swing = random.uniform(3, 6)
    leaf.wind = 0
    leaf.last_mouse_x = 0
    leaf.every_frame(feel_the_wind)
    leaf.every_frame(fall)
    return leaf


def feel_the_wind(leaf, scene):
    mouse_step = scene.mouse.x - leaf.last_mouse_x
    leaf.last_mouse_x = scene.mouse.x
    if scene.mouse.is_near(leaf, distance=18):
        leaf.wind = max(-45, min(45, leaf.wind + 2 * mouse_step))
    leaf.x += leaf.wind * scene.seconds
    leaf.y -= abs(leaf.wind) / 2 * scene.seconds
    leaf.wind *= max(0, 1 - scene.seconds)


def fall(leaf, scene):
    is_lying_down = leaf.y >= leaf.ground_y
    if is_lying_down:
        return
    swing = scene.wave(seconds=leaf.seconds_to_swing, delay=leaf.ground_y)
    leaf.x += (leaf.drift + 6 * swing) * scene.seconds
    leaf.y += (5 - 2 * abs(swing)) * scene.seconds
    leaf.versions = choose_pose(swing)


def choose_pose(swing):
    share = (swing + 1) / 2
    last_pose = len(LEAF_POSES) - 1
    return LEAF_POSES[round(share * last_pose)]


def return_after_a_rest(leaf, scene):
    is_lying_down = leaf.y >= leaf.ground_y
    if is_lying_down:
        leaf.seconds_to_rest -= scene.seconds
    if leaf.seconds_to_rest < 0:
        return_to_the_crown(leaf)


def return_to_the_crown(leaf):
    x, y, width, height = leaf.crown
    leaf.x = x + random.uniform(-width, width) / 2
    leaf.y = y + random.uniform(-height, height) / 2
    leaf.seconds_to_rest = random.uniform(1, 5)


if __name__ == "__main__":
    scene = Scene()
    add_falling_leaves(scene, x=0, y=20, width=80, height=30, ground_y=85)
    scene.play()
