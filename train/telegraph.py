from ascicle import Group, Scene, Sprite, slide

SMALL_POLE = "--+--" + "\n  |  " * 10
LARGE_POLE = "o__o_|_o__o\n     |     \n  o__|__o  " + "\n     |     " * 21
SMALL_WIRE = "'---...._________________________....---'"
LARGE_WIRE = r"""
'''---...___                                                      ___...---'''
            '''----......________________________......----'''            
"""


def add_telegraph_line(scene, y):
    for x in range(-150, 150, 50):
        pole = make_pole(x, y)
        slide(pole, speed=-20)
        scene.add(pole)


def make_pole(x, y, scale=1, layer=0):
    pole = Group(x=x, y=y, scale=scale, layer=layer)
    pole.add(Sprite(SMALL_WIRE, LARGE_WIRE, x=25, y=-22.5, height=2.2, colour="haze", flat=True))
    pole.add(Sprite(SMALL_POLE, LARGE_POLE, y=-12, height=24, colour="soft red", flat=True))
    return pole


if __name__ == "__main__":
    scene = Scene()
    add_telegraph_line(scene, y=70)
    scene.play()
