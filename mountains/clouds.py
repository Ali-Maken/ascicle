from ascicle import Ball, Group, Scene, slide


def add_clouds(scene):
    for x, y, scale in [(-60, 25, 0.75), (50, 17, 0.9), (125, 24, 0.6)]:
        cloud = make_cloud(x, y, scale)
        slide(cloud, speed=-1, loop=260)
        cloud.every_frame(drift_towards_the_mouse)
        scene.add(cloud)


def make_cloud(x, y, scale=1):
    cloud = Group(x=x, y=y, scale=scale)
    add_puffs(cloud, x=0, y=0, brightness=0.7)
    add_puffs(cloud, x=1, y=3, brightness=0.5)
    return cloud


def add_puffs(cloud, x, y, brightness):
    for across, up, width, height in [(-19, 0, 12, 7), (-9, 3, 14, 12), (4, 5, 16, 15), (16, 1, 13, 9), (0, -2, 48, 5)]:
        puff = Ball(x=x + across, y=y - up, width=width, height=height, colour=[24, 67, 110], flat=True)
        puff.brightness = brightness
        puff.letters = ".:coeO08"
        puff.grain = 0.3
        cloud.add(puff)


def drift_towards_the_mouse(cloud, scene):
    is_mouse_in_the_sky = scene.mouse.y < 45
    cloud.speed = scene.mouse.x / 10 if is_mouse_in_the_sky else -1


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_cloud(x=0, y=50, scale=2.5))
    scene.play()
