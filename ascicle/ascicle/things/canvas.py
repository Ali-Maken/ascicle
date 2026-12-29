from ascicle.picture.colours import check_colour
from ascicle.things.thing import Group, Thing


class Text(Thing):
    def __init__(self, text, x=0, y=0, colour="white", layer=0):
        check_colour(colour)
        super().__init__(x, y, layer)
        self.text = text
        self.colour = colour


class Canvas(Group):
    def write(self, text, x=0, y=0, colour="white"):
        self.add(Text(text, x, y, colour))

    def clear(self):
        for thing in self.things:
            thing.group = None
        self.things = []
