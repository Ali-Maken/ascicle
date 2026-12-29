from ascicle.picture.colours import check_colour
from ascicle.things.corners import find_box_corners
from ascicle.things.mistakes import refuse_to_turn_the_sky
from ascicle.things.thing import Thing
from ascicle.tools.place import find_whole


class Sky(Thing):
    def __init__(self, layer):
        super().__init__(x=0, y=50, layer=layer)

    def find_outline(self):
        view = find_whole(self).view
        if view is None:
            return []
        return find_box_corners(*view.find_size_of(view.columns, view.rows))


class Backdrop(Sky):
    def __init__(self, top="black", bottom="navy", middle=None, brightness=0.35, layer=-100):
        for colour in (top, bottom, middle or top):
            check_colour(colour)
        super().__init__(layer)
        self.top = top
        self.middle = middle
        self.bottom = bottom
        self.brightness = brightness

    def rotate(self, degrees, seconds=0, forever=False):
        refuse_to_turn_the_sky()


class Stars(Sky):
    def __init__(self, count=150, colour="white", layer=-99):
        check_colour(colour)
        super().__init__(layer)
        self.count = count
        self.colour = colour
        self.time = 0
        self.every_frame(twinkle)


def twinkle(stars, scene):
    stars.time = scene.time
