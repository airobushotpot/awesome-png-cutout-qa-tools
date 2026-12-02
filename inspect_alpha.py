"""Make a contact sheet for reviewing the visible edges of a PNG cutout."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw


MAX_PIXELS = 8_000_000


def inspect_png(source: Path, output: Path) -> None:
    with Image.open(source, formats=["PNG"]) as image:
        if getattr(image, "n_frames", 1) != 1:
            raise ValueError("Choose a single-frame PNG.")
        width, height = image.size
        if width * height > MAX_PIXELS:
            raise ValueError("Choose an image with eight million pixels or fewer.")
        cutout = image.convert("RGBA")

    sheet = Image.new("RGB", (width * 3, height))
    for column, background in enumerate(("#FFFFFF", "#15171A")):
        backdrop = Image.new("RGBA", cutout.size, background)
        composite = Image.alpha_composite(backdrop, cutout)
        sheet.paste(composite.convert("RGB"), (column * width, 0))

    alpha = cutout.getchannel("A")
    sheet.paste(alpha.convert("RGB"), (width * 2, 0))
    with output.open("xb") as file:
        sheet.save(file, format="PNG")

    histogram = alpha.histogram()
    print(f"Source size        {width} x {height}")
    print(f"Fully transparent  {histogram[0]:,} pixels")
    print(f"Partially opaque   {sum(histogram[1:255]):,} pixels")
    print(f"Fully opaque       {histogram[255]:,} pixels")
    print(f"Contact sheet      {output}")


def write_demo(output: Path) -> None:
    image = Image.new("RGBA", (420, 280))
    draw = ImageDraw.Draw(image)

    # Draw the handle and clear its interior before adding a deliberate defect.
    draw.ellipse((222, 79, 337, 201), fill="#274C62")
    draw.ellipse((238, 98, 315, 183), fill=(0, 0, 0, 0))
    draw.rectangle((288, 112, 302, 128), fill="#E8E0D6")

    # A semi-transparent white band simulates light color left around the body.
    draw.rounded_rectangle(
        (66, 51, 253, 226), radius=26, fill=(255, 255, 255, 120)
    )
    draw.rounded_rectangle((70, 55, 249, 222), radius=24, fill="#274C62")
    draw.rounded_rectangle((88, 75, 104, 202), radius=8, fill="#47758C")

    with output.open("xb") as file:
        image.save(file, format="PNG")
    print(f"Synthetic fixture  {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    inspect = commands.add_parser("inspect", help="Create an edge contact sheet")
    inspect.add_argument("source", type=Path)
    inspect.add_argument("output", type=Path)

    demo = commands.add_parser("demo", help="Draw a synthetic cutout")
    demo.add_argument("output", type=Path)

    arguments = parser.parse_args()
    try:
        if arguments.command == "inspect":
            inspect_png(arguments.source, arguments.output)
        else:
            write_demo(arguments.output)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
