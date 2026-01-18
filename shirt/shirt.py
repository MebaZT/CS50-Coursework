import sys
from PIL import Image
from PIL import ImageFilter
from PIL import ImageOps
import os

def main():
    if len(sys.argv) == 3:
        if sys.argv[2].lower().endswith(".jpeg") or sys.argv[2].lower().endswith(".png") or sys.argv[2].lower().endswith(".jpg"):
            overlay_img(sys.argv[1], sys.argv[2])
        else:
            sys.exit("Invalid output")
    elif len(sys.argv) <= 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

def overlay_img(input, output):
    try:
        input_path, input_extension = os.path.splitext(input.lower())
        output_path, output_extension = os.path.splitext(output.lower())
        if input_extension != output_extension:
            sys.exit("Input and output have different extensions")
        with Image.open(input) as img_i, Image.open("shirt.png") as shirt:
            size_s = shirt.size
            result = ImageOps.fit(img_i, size = size_s)
            result.paste(shirt, shirt)
            result.save(output)


    except FileNotFoundError:
        sys.exit("Input doesn't exist")


if __name__ == "__main__":
    main()
