
from PIL import Image

SAVE_PATH = 'C:/Users/charl/Documents/Scripts/portfolio/public/Cars/palette.png'

def run(data):

    img = Image.new('RGB', (len(data), 1))
    img.putdata(data)
    img.save(SAVE_PATH)

    return img

run([
    (235, 235, 230),
    (35, 35, 38),
    (110, 112, 115),
    (150, 152, 155),
    (55, 70, 95),
    (120, 45, 45),
    (70, 72, 75),
    (205, 200, 190),
    (65, 85, 110),
    (85, 30, 35),
    (95, 98, 100),
    (45, 65, 50),
    (160, 145, 120),
    (145, 120, 80),
    (170, 105, 55),
]).show()
