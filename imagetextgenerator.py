"""
Generates an image with cenetered text using PIL library.
"""

import os
from PIL import Image, ImageDraw, ImageFont


def generate_image(size=(1920, 1080), color=(255,255,255), text="", filename="", textsize=100):
    image = Image.new("RGB", size, color)
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype("arial.ttf", textsize)

    #Calculate text size
    bound = draw.textbbox((0, 0), text, font=font)
    w, h = bound[2] - bound[0], bound[3] - bound[1]


    #Center the text
    position = ((size[0] - w) / 2, (size[1] - h) / 2)
    draw.text(position, text, fill=(0, 0, 0), font=font)

    #Save the image and return the path
    image.save(filename)
    return os.path.abspath(filename)


def main():
    colors = {
        "white": (255, 255, 255),
        "blue": (0, 0, 255),
        "red": (255, 0, 0),
        "green": (0, 255, 0),
        "yellow": (255, 255, 0),
        "purple": (128, 0, 128)
    }
    choice = input("Enter Background Colour (white, blue, red, green, yellow, purple): ").lower()
    if choice in colors:
        color = colors[choice]
    else:
        print("Invalid colour choice, using white.")
        color = (255, 255, 255)

    text = input("Enter the text to display on the image: ")
    textsize = input("Enter the text size: ")
    if not textsize.isdigit():
        print("Invalid text size, using default of 100.")
        textsize = 100

    out = generate_image(text=text, filename="imagetext.png", textsize=int(textsize), color=color)
    print(f"Saved image to {out}")
    try:
        os.startfile(out)
    except Exception as exc:
        print(f"Could not open image: {exc}")

main()
loop = 'y'
while loop := input("again? (y/n) ").lower() == "y":
    main()