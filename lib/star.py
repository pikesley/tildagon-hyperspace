from random import randint

from ..common.conf import conf
from ..common.map_value import map_value
from ..common.rgb_from_hue import rgb_from_hue


class Star:
    """A Star."""

    def __init__(self, hue=1.0):
        """Construct."""
        self.conf = conf(__file__)
        self.x = randint(-120, 120)
        self.y = randint(-120, 120)
        self.z = randint(*self.conf["z-range"])

        self.hue = hue
        self.colour = rgb_from_hue(self.hue)
        self.pz = self.z
        self.speed = self.conf["speed"]

    def update(self, hue):
        """Update."""
        self.z = self.z - self.speed
        if self.z < 10:
            self.hue = hue
            self.colour = rgb_from_hue(self.hue)

            self.z = randint(*self.conf["z-range"])
            self.x = randint(-120, 120)
            self.y = randint(-120, 120)
            self.pz = self.z

    def draw(self, ctx):
        """Draw."""
        ctx.rgb(*self.colour)
        sx = map_value(self.x / self.z, 0, 1, 0, 120)
        sy = map_value(self.y / self.z, 0, 1, 0, 120)

        px = map_value(self.x / self.pz, 0, 1, 0, 120)
        py = map_value(self.y / self.pz, 0, 1, 0, 120)
        self.pz = self.z
        ctx.move_to(px, py)
        ctx.line_to(sx, sy)

        ctx.stroke()
