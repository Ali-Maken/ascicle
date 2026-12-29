from ascicle import slide


def swim(fish, speed):
    fish.calm_speed = abs(speed)
    slide(fish, speed, loop=220)
    fish.every_frame(flee_from_the_mouse)
    fish.every_frame(turn_around)


def flee_from_the_mouse(fish, scene):
    is_scared = scene.mouse.is_near(fish, distance=22)
    if is_scared:
        away_x, _ = scene.mouse.way_to(fish)
        fish.speed += 60 * away_x * scene.seconds
        return

    calm_speed = fish.calm_speed if fish.speed > 0 else -fish.calm_speed
    fish.speed += (calm_speed - fish.speed) * scene.seconds


def turn_around(fish, scene):
    fish.flipped = fish.speed < 0
