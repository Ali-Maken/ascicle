class Thing:
    def __init__(self, x, y, layer):
        self.x = x
        self.y = y
        self.layer = layer
        self.movements = []

    def every_frame(self, function):
        self.movements.append(function)

    def move(self, scene):
        for function in self.movements:
            function(self, scene)
