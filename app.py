from random import random

from events.input import BUTTON_TYPES, Buttons
from system.eventbus import eventbus
from system.patterndisplay.events import PatternDisable
from tildagonos import tildagonos

import app

from .common.background import Background
from .common.conf import conf
from .common.gamma import gamma_corrections
from .common.rgb_from_hue import rgb_from_hue
from .lib.star import Star


class Hyperspace(app.App):
    """Hyperspace."""

    def __init__(self):
        """Construct."""
        eventbus.emit(PatternDisable())
        self.button_states = Buttons(self)
        self.hue = random()
        self.stars = [Star(hue=self.hue)]
        self.conf = conf(__file__)

    def update(self, _):
        """Update."""
        self.scan_buttons()
        self.hue += 0.001

        if len(self.stars) < self.conf["stars"] and random() > 0.95:
            self.stars.append(Star(hue=self.hue))

        for star in self.stars:
            star.update(hue=self.hue)

        self.light_leds()

    def draw(self, ctx):
        """Draw."""
        self.overlays = []
        self.overlays.append(
            Background(
                inner_colour=rgb_from_hue(self.hue),
                outer_colour=(0, 0, 0),
            )
        )

        for star in self.stars:
            self.overlays.append(star)

        self.draw_overlays(ctx)

    def scan_buttons(self):
        """Buttons."""
        if self.button_states.get(BUTTON_TYPES["CANCEL"]):
            self.button_states.clear()
            self.minimise()

        if self.button_states.get(BUTTON_TYPES["CONFIRM"]):
            self.button_states.clear()
            self.stars = [Star(hue=self.hue)]

    def light_leds(self):
        """Light lights."""
        brightness = self.conf["led-brightness"]

        colour = [
            gamma_corrections[int(c * brightness * 255)] for c in rgb_from_hue(self.hue)
        ]

        for index in range(18):
            tildagonos.leds[index + 1] = colour

        tildagonos.leds.write()


__app_export__ = Hyperspace
