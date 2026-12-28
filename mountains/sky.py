import random

from ascicle import Backdrop, Ball, Text, slide


def add_dawn(scene):
    scene.add(Backdrop(top="midnight purple", middle="orange", bottom="midnight purple", brightness=0.7))
    scene.add(Ball(x=48, y=28, width=12, height=12, colour="cream", flat=True, glow=12))
    scene.add(Ball(x=48, y=82, width=12, height=12, colour="cream", flat=True, brightness=0.6))


def add_clouds(scene):
    for x in range(-150, 150, 15):
        y, width = random.randint(4, 27), random.randint(20, 55)
        cloud = Ball(x=x, y=y, width=width, height=4, colour="pink", flat=True, brightness=0.6)
        slide(cloud, speed=-1.5)
        cloud.every_frame(drift_towards_the_mouse)
        scene.add(cloud)


def drift_towards_the_mouse(cloud, scene):
    is_mouse_in_the_sky = scene.mouse.y < 45
    if is_mouse_in_the_sky:
        cloud.speed = scene.mouse.x / 10


def add_birds(scene):
    birds = Text("       v\n v  v   \nv       \n   v    ", x=-52, y=14, colour="cream", layer=1)
    slide(birds, speed=3)
    scene.add(birds)
