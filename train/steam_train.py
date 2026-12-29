from ascicle import Group, Scene
from carriage import make_carriage
from locomotive import make_locomotive
from smoke import make_smoke


def make_steam_train(x, y, scale=1, layer=0):
    train = Group(x=x, y=y, scale=scale, layer=layer)
    smoke = make_smoke(x=40, y=-12)
    smoke.y_on_screen = y - 12 * scale
    smoke.scale_on_screen = scale
    train.add(smoke)
    for carriage_x in [-40, -17.5, 5]:
        train.add(make_carriage(carriage_x, y=-5.7))
    train.add(make_locomotive(x=31, y=-5.7))
    return train


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_steam_train(x=-5, y=75, scale=1.4))
    scene.play()
