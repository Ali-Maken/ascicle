import math

from ascicle.things.mistakes import check_not_zero


def slide(thing, speed, loop=300):
    check_not_zero("loop", loop)
    thing.speed = speed

    def slide_and_come_back(thing, scene):
        new_x = thing.x + thing.speed * scene.pace * scene.seconds
        thing.x = (new_x + loop / 2) % loop - loop / 2

    thing.every_frame(slide_and_come_back)


def orbit(thing, around, width, height, seconds, start=0):
    check_not_zero("seconds", seconds)
    usual_scale = thing.scale
    thing.way_round = start

    def circle(thing, scene):
        thing.way_round += scene.pace * scene.seconds / seconds
        angle = thing.way_round * 2 * math.pi
        nearness = math.sin(angle)
        thing.x = around.x + width / 2 * math.cos(angle)
        thing.y = around.y + height / 2 * nearness
        thing.layer = around.layer + (thing.y - around.y) / 100
        thing.scale = usual_scale * (1 + 0.3 * nearness)

    thing.every_frame(circle)
