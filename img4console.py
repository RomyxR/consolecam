from PIL import Image

#grad_from_internet = " .,:;!il|/\()1{[]?><~+_-=*^\"tfjrxnuvczmwqpdbkhaoXYUJCLQ0OZ#MW&8%B$@"
#my_grad =" .,-~^\"*!%$#@▒▓█"
#grad_onigiri =" .:!/r(l1Z4H9W8$@"

def img_draw_ascii(image_file: str, gradient: str = " .:!/r(l1Z4H9W8$@", pixel_step: int = 1, char_repeat: int = 2, cursor_in_home: bool = False):
    if cursor_in_home:
        print("\033[H", end="")
    
    img = Image.open(image_file) 
    pix = img.load()
    img_x, img_y = img.size
    
    brightness_divider = round(255 / (len(gradient) - 1))

    def getpix(x, y):
        bw_px = (pix[x, y][0] + pix[x, y][1] + pix[x, y][2]) // 3
        index = round(bw_px / brightness_divider)
        return min(index, len(gradient) - 1)
    for y in range(0, img_y, pixel_step):
        line = ""
        for x in range(0, img_x, pixel_step):
            char = gradient[getpix(x, y)]
            line += char * char_repeat
        print(line, flush=True)

def img_draw_ansi_escape(image_file: str, char: str = "█", pixel_step: int = 1, char_repeat: int = 2, cursor_in_home: bool = False):
    if cursor_in_home:
        print("\033[H", end="")
    
    img = Image.open(image_file)
    pixels = img.load()
    width, height = img.size

    for y in range(0, height, pixel_step):
        line = ""
        for x in range(0, width, pixel_step):
            r, g, b = pixels[x, y][:3]
            line += f"\033[38;2;{r};{g};{b}m{char * char_repeat}"
        line += "\033[0m"
        print(line, flush=True)

def img_draw_ascii_str(image_file: str, gradient: str = " .:!/r(l1Z4H9W8$@", pixel_step: int = 1, char_repeat: int = 2, cursor_in_home: bool = False):
    if cursor_in_home:
        print("\033[H", end="")
    
    img = Image.open(image_file) 
    pix = img.load()
    img_x, img_y = img.size
    
    brightness_divider = round(255 / (len(gradient) - 1))

    def getpix(x, y):
        bw_px = (pix[x, y][0] + pix[x, y][1] + pix[x, y][2]) // 3
        index = round(bw_px / brightness_divider)
        return min(index, len(gradient) - 1)
    
    lines = []
    for y in range(0, img_y, pixel_step):
        line = ""
        for x in range(0, img_x, pixel_step):
            char = gradient[getpix(x, y)]
            line += char * char_repeat
        lines.append(line)
    
    return "\n".join(lines)

def img_draw_ansi_escape_str(image_file: str, char: str = "█", pixel_step: int = 1, char_repeat: int = 2, cursor_in_home: bool = False):
    if cursor_in_home:
        print("\033[H", end="")
    
    img = Image.open(image_file)
    pixels = img.load()
    width, height = img.size

    lines = []
    for y in range(0, height, pixel_step):
        line = ""
        for x in range(0, width, pixel_step):
            r, g, b = pixels[x, y][:3]
            line += f"\033[38;2;{r};{g};{b}m{char * char_repeat}"
        line += "\033[0m"
        lines.append(line)
    
    return "\n".join(lines) + "\033[0m"