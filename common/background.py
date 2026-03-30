class Background:
    """Background."""

    def __init__(self, outer_colour=(255, 0, 255), inner_colour=(0, 0, 0), opacity=0.4):
        """Construct."""
        self.outer_colour = [int(x * 255) for x in outer_colour]
        self.inner_colour = [int(x * 127) for x in inner_colour]
        self.opacity = opacity

    def draw(self, ctx):
        """Draw ourself."""
        ctx.radial_gradient(0, 0, 0, 0, 0, 120)

        print(self.inner_colour, self.opacity)
        print(self.outer_colour, self.opacity)
        ctx.add_stop(0.0, self.inner_colour, self.opacity)
        ctx.add_stop(0.5, self.outer_colour, self.opacity)

        ctx.rectangle(-120, -120, 240, 240).fill()
