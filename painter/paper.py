from PIL import Image, ImageDraw

from options import Tool, WEEKDAYS

from .picture import Picture

class Paper(Picture):

    def __init__(self, options: Options):
        super().__init__(options.output_file_name,
                         options.background)
        self.options = options
        # Just for convenience
        self.style = self.options.style

    def print_border(self):
        self.rectangle(self.m.MARGIN_LEFT, self.m.MARGIN_TOP, self.m.MARGIN_LEFT + self.m.CLIENTW, self.m.CLIENTH)

    # Prints grid on a paper
    def grid(self):
        stepy = self.m.CLIENTH / self.m.HOURS
        draw = ImageDraw.Draw(self.image)

        for i in range(0,self.m.HOURS):
            y = i * stepy
            p1 = (self.m.MARGIN_LEFT, self.m.MARGIN_TOP + y)
            p2 = (self.m.MARGIN_LEFT + self.m.CLIENTW, self.m.MARGIN_TOP + y)
            points = [p1, p2]
            draw.line(points, fill=self.style.hour_line_color, width=1)
            self.text(p1[0], p1[1], "{0}:00".format(self.m.FIRST_HOUR_TIME + i), 25)

        start_line = self.m.MARGIN_LEFT + self.m.GUTTER

        for i in range(0,self.m.DAYS):
            x = i * self.m.DAY_WIDTH
            p1 = (start_line + x, self.m.MARGIN_TOP)
            p2 = (start_line + x, self.m.CLIENTH)
            points = [p1, p2]
            draw.line(points, fill=self.style.day_line_color, width=1)

    def print_labels(self):
        draw = ImageDraw.Draw(self.image)
        start_line = self.m.MARGIN_LEFT + self.m.GUTTER
        font_size = 40

        for i in range(0, self.m.DAYS):
            xd = i * self.m.DAY_WIDTH
            x = start_line + xd
            y = 0
            day = self.week_days[i] # symbol
            label = WEEKDAYS[day] # full name
            self.rectangle(x, y, x + self.m.DAY_WIDTH, y + self.m.MARGIN_TOP, fill=self.style.header_back_color)
            self.text(x, y, label, font_size, color=self.style.header_front_color)

