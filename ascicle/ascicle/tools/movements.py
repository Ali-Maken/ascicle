import math

from ascicle.things.mistakes import check_not_zero
from ascicle.tools.mistakes import check_numbers, check_time
from ascicle.tools.place import find_depth_of, find_own_direction, find_screen_direction, find_spot_of


def glide(thing, seconds, forever=False, **goals):
    goals = {name: goal for name, goal in goals.items() if goal is not None}
    check_time(seconds, forever)
    check_numbers(**goals)
    is_leaving_an_orbit = thing.nearness != 1 and ("x" in goals or "y" in goals)
    if is_leaving_an_orbit:
        glide(thing, seconds, nearness=1, depth=0)
    for name, goal in goals.items():
        stop(thing, name)
        is_at_once = seconds == 0
        if is_at_once:
            setattr(thing, name, goal)
        else:
            glide_slowly(thing, name, goal, seconds, forever)


def glide_slowly(thing, name, goal, seconds, forever):
    start = getattr(thing, name)
    share = 0

    def step(thing, scene):
        nonlocal share
        share += scene.pace * scene.seconds / seconds
        has_arrived = share >= 1 and not forever
        if has_arrived:
            setattr(thing, name, goal)
            stop(thing, name)
            return
        setattr(thing, name, start + (goal - start) * (share if forever else soften(share)))

    start_moving(thing, step, name)
    if not forever:
        thing.goals[name] = goal


def soften(share):
    return share * share * (3 - 2 * share)


def slide(thing, speed, loop):
    check_numbers(speed=speed, loop=loop)
    check_not_zero("loop", loop)
    thing.speed = speed

    def slide_and_come_back(thing, scene):
        right, down = find_screen_direction(thing, thing.x, thing.y)
        new_right = right + thing.speed * scene.pace * scene.seconds
        thing.x, thing.y = find_own_direction(thing, (new_right + loop / 2) % loop - loop / 2, down)

    start_moving(thing, slide_and_come_back, "x")


def orbit(thing, around, width, height, seconds, start):
    check_numbers(width=width, height=height, seconds=seconds, start=start)
    check_not_zero("seconds", seconds)
    thing.way_round = start
    farthest_forward = math.sqrt(max(0, width**2 - height**2)) / 2

    def circle(thing, scene):
        thing.way_round += scene.pace * scene.seconds / seconds
        angle = thing.way_round * 2 * math.pi
        way_forward = math.sin(angle)
        middle_x, middle_y = find_spot_of(around, thing)
        middle_layer = 0 if around is thing.group else around.layer
        thing.x = middle_x + width / 2 * math.cos(angle)
        thing.y = middle_y + height / 2 * way_forward
        thing.layer = middle_layer + (thing.y - middle_y) / 100
        thing.nearness = 1 + 0.3 * way_forward
        thing.depth = find_depth_of(around, thing) + farthest_forward * way_forward

    start_moving(thing, circle, "x", "y", "nearness", "depth")


def start_moving(thing, movement, *names):
    for name in names:
        stop(thing, name)
    for name in names:
        thing.running[name] = movement
    thing.every_frame(movement)


def stop(thing, name):
    movement = thing.running.get(name)
    if movement is None:
        return

    thing.movements.remove(movement)
    thing.running = {other: running for other, running in thing.running.items() if running is not movement}
    thing.goals.pop(name, None)


def find_start(thing, name, seconds):
    is_at_once = seconds == 0
    if is_at_once:
        return getattr(thing, name)
    return thing.goals.get(name, getattr(thing, name))
