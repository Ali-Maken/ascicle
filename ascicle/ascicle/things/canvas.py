from ascicle.picture.colours import check_colour
from ascicle.things.corners import find_box_corners
from ascicle.things.mistakes import refuse_to_resize_words
from ascicle.things.thing import Group, Thing
from ascicle.tools.place import find_place, find_whole


class Text(Thing):
    stays_upright = True

    def __init__(self, text, x=0, y=0, colour="white", layer=0):
        check_colour(colour)
        super().__init__(x, y, layer)
        self.text = text
        self.colour = colour

    def scale_to(self, scale, seconds=0):
        refuse_to_resize_words()

    def find_outline(self):
        view, scale = find_whole(self).view, find_place(self).scale
        is_shown = view is not None and scale > 0
        if not is_shown:
            return []

        lines = str(self.text).split("\n")
        width, height = view.find_size_of(max(map(len, lines)), len(lines))
        return find_box_corners(width / scale, height / scale)


class Canvas(Group):
    def write(self, text, x=0, y=0, colour="white"):
        self.add(Text(text, x, y, colour))

    def clear(self):
        for thing in self.things:
            thing.group = None
        self.things = []
