from ascicle.picture.colours import check_colour
from ascicle.things.thing import Thing


class Stars(Thing):
    def __init__(self, count=150, colour="white", layer=-99):
        check_colour(colour)
        super().__init__(x=0, y=0, layer=layer)
        self.count = count
        self.colour = colour
        self.time = 0
        self.every_frame(twinkle)


def twinkle(stars, scene):
    stars.time = scene.time
