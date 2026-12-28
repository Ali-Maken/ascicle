from ascicle import Ball, Box, Group, Particles, Text, slide


def add_highway(scene):
    scene.add(Box(y=93, width=400, height=7, colour="dark grey", flat=True, brightness=0.8, layer=4))
    add_lines(scene)
    add_lamps(scene)


def add_lines(scene):
    for x in range(-150, 150, 15):
        line = Text("----", x=x, y=93, colour="cream", layer=4)
        slide(line, speed=-25)
        scene.add(line)


def add_lamps(scene):
    for x in range(-150, 150, 50):
        lamp = Group(x=x, y=90, layer=3)
        lamp.add(Box(y=-7, width=1, height=14, colour="grey", flat=True, brightness=0.5))
        lamp.add(Ball(x=1, y=-14, width=3, height=2, colour="yellow", glow=9))
        slide(lamp, speed=-25)
        scene.add(lamp)


def add_bike(scene):
    bike = Group(x=-20, y=88, layer=5)
    rider = Text("    O     \n   /|_    \n          ", colour="cream")
    cruiser = Text("          \n ,_   _\\_ \n(O)===-(O)", colour="red")
    headlight = Ball(x=6, width=1, height=1, colour="cream", glow=7)
    tail_light = Particles(x=-5.5, y=1, per_second=30, lifetime=0.5, speed_x=-20, size=1, colour="red")
    bike.add(tail_light, headlight, cruiser, rider)
    bike.every_frame(speed_up_while_the_mouse_is_held)
    scene.add(bike)


def speed_up_while_the_mouse_is_held(bike, scene):
    if scene.mouse.is_down:
        scene.pace = min(3, scene.pace + 2 * scene.seconds)
    else:
        scene.pace = max(1, scene.pace - scene.seconds)
