from ascicle import Group, Polygon, Scene


def make_mountains(x, y, scale=1, layer=0):
    mountains = Group(x=x, y=y, scale=scale, layer=layer)
    left_peaks = [(-190, 0), (-150, -14), (-100, -8), (-60, -18), (-34, -8), (-20, -15), (-12, -21), (-6, -23)]
    right_peaks = [(2, -31), (9, -25), (15, -23), (24, -15), (32, -18), (44, -24), (56, -17), (80, -8), (190, 0)]
    foothills = [(-190, 0), (-120, -9), (-70, -4), (-40, -8), (-16, -3), (14, -4), (36, -11), (64, -15), (190, 0)]
    mountains.add(make_ridge(left_peaks + right_peaks, colour=[60], brightness=0.6))
    mountains.add(make_ridge(foothills, colour=[59], brightness=0.45))
    return mountains


def make_ridge(corners, colour, brightness):
    ridge = Polygon(corners, colour=colour, flat=True, brightness=brightness, outline=colour)
    ridge.letters = ".,:;/"
    ridge.grain = 0.5
    return ridge


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_mountains(x=0, y=60))
    scene.play()
