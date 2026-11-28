from PIL import Image, ImageDraw, ImageColor, ImageFont, UnidentifiedImageError
from options import Tool, WEEKDAYS
from .measurements import Measurements

class Picture:
    # A4 Landscape 300dpi
    WIDTH = 3508
    HEIGHT = 2480

    def __init__(self, file_path, background=""):
        self.m = Measurements(3508, 2408)
        self.file_path = file_path
        self.white = (255, 255, 255)
        self.black = (0, 0, 0)
        self.font = "./res/noto-sans.regular.ttf"
        self.week_days = []
        self.start_image(background)
    
    def start_image(self, background_file: str) -> None:
        create_empty = True

        if not Tool.string_null_or_empty(background_file):
            try:
                with Image.open(background_file) as pfile:
                    pfile.verify()

                with Image.open(background_file) as pfile:
                    self.image = pfile.convert("RGB").resize((self.m.WIDTH, self.m.HEIGHT))
                    create_empty = False

            except (UnidentifiedImageError, OSError) as error:
                print(f"File provided for background is not a valid picture: {background_file}")
        
        if create_empty:
            self.image = Image.new("RGB", (self.m.WIDTH, self.m.HEIGHT), "white")


    def update_measurements_according_to_plan(self, number_of_days, number_of_persons, first_hour, last_hour):
        self.m.update_by_plan(number_of_persons, number_of_days, first_hour, last_hour)

    # Prints rectangle
    def rectangle(self, x1, y1, x2, y2, outline=None, width=2, fill=None):
        draw = ImageDraw.Draw(self.image)
        color = None

        if fill is not None:
            if type(fill) is tuple:
                color = fill
            else:
                color = ImageColor.getrgb(fill)

        draw.rectangle(
            (x1, y1, x2, y2),
            outline=outline,
            width=width,
            fill=color
        )

    # Prints text on given position
    def text(self, x, y, caption, size, color=None, background_is_dark=False):
        draw = ImageDraw.Draw(self.image)
        ufont = ImageFont.truetype(self.font, size)
        p = (x, y)

        front_color = color
        if front_color is None:
            front_color = self.white if background_is_dark else self.black

        draw.text(p, caption, fill=front_color, font=ufont)
    
    def paragraph(self, x: int, y: int, lines: [str], size: int, available_space: int, background_is_dark: bool=False) -> int:
        # returns count of added lines
        cnt = 0
        draw = ImageDraw.Draw(self.image)
        ufont = ImageFont.truetype(self.font, size)
        max_lines = int(available_space / size)
        if max_lines == 0:
            self.text(x, y, lines[0], size, background_is_dark=background_is_dark)
            return 1
        else:
            r = min(max_lines, len(lines))
            for i in range(0, r):
                self.text(x, y, lines[i], size, background_is_dark=background_is_dark)
                y += size + 5
            return r

    # Measuring text length in pixels
    def text_length(self, text, size) -> int:
        draw = ImageDraw.Draw(self.image)
        ufont = ImageFont.truetype(self.font, size)
        return draw.textlength(text, font=ufont, font_size=size)

    def save(self):
        self.image.save(self.file_path)
    
    def get_color(self, color):
        return ImageColor.getrgb(color)
