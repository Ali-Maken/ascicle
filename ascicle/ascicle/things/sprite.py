from ascicle.picture.colours import check_colour
from ascicle.things.mistakes import check_sprite
from ascicle.things.thing import Thing


class Sprite(Thing):
    def __init__(self, *versions, x=0, y=0, height=10, scale=1, colour="white", brightness=1, flat=False, layer=0):
        check_sprite(versions)
        check_colour(colour)
        super().__init__(x, y, layer, scale)
        self.versions = versions
        self.height = height
        self.colour = colour
        self.brightness = brightness
        self.flat = flat
