from enum import Enum
from PIL import Image
import numpy as np
import pygame as pg

TileType = Enum(
    "TileType",
    {
        "EMPTY": 0,
        "GRASS": 1,
        "DIRT": 2,
        "WATER": 3,
        "SAND": 4,
        "STONE": 5,
        "SNOW": 6,
        "LAVA": 7,
    },
)


def get_tile_color(tile: TileType) -> pg.Color:
    match tile:
        case TileType.EMPTY:
            return pg.Color(200, 200, 200)
        case TileType.GRASS:
            return pg.Color(100, 150, 100)
        case TileType.DIRT:
            return pg.Color(150, 100, 100)
        case TileType.WATER:
            return pg.Color(0, 100, 200)
        case TileType.SAND:
            return pg.Color(255, 255, 0)
        case TileType.STONE:
            return pg.Color(100, 100, 100)
        case TileType.SNOW:
            return pg.Color(255, 255, 255)
        case TileType.LAVA:
            return pg.Color(255, 0, 0)


def read_file(filename):
    """Parse file and return list of map arrays"""
    with open(filename, "r") as f:
        content = f.read()

    maps = []
    sections = content.split("-\n")

    for section in sections:
        if not section.strip():
            continue

        lines = []
        for idx, line in enumerate(section.strip().split("\n")):
            stripped = line.strip()
            if not stripped:
                raise ValueError(f"Line {idx+1} in section is empty")
            if len(stripped) != 8:
                raise ValueError(
                    f"Line {idx+1} in section does not have exactly 8 characters: '{stripped}'"
                )
            lines.append(stripped)

        if len(lines) != 8:
            raise ValueError(
                f"Section does not have exactly 8 lines: {section}"
            )
        if not lines:
            raise ValueError(f"Invalid section: {section}")

        # height = len(lines)
        # width = len(lines[0]) if lines else 0

        # # Create array: 1 where '1' appears, 0 where '#' appears
        map_array = np.zeros((8, 8), dtype=np.uint8)

        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                map_array[y, x] = 1 if char == "1" else 0

        maps.append(map_array)

    return maps


def render_map_to_image(map_array, pixel_size=1, output_path=None):
    """
    Render map array to image
    pixel_size: Size of each tile in pixels (1, 2, 4, 8, 16, 32, 64, etc.)
    """
    height, width = map_array.shape
    img_height = height * pixel_size
    img_width = width * pixel_size

    # Create image: white for '1', black for '#' (0)
    img = Image.new("RGB", (img_width, img_height), color="black")
    pixels = img.load()

    pg_color = get_tile_color(TileType.GRASS)
    color = (pg_color.r, pg_color.g, pg_color.b)

    for y in range(height):
        for x in range(width):
            px_color = color if map_array[y, x] == 1 else (0, 0, 0)
            # Fill pixel_size x pixel_size block
            for py in range(pixel_size):
                for px in range(pixel_size):
                    pixels[x * pixel_size + px, y * pixel_size + py] = px_color

    if output_path:
        img.save(output_path)

    return img


def join_images(image_paths, output_path="joined.png", bg_color=(0, 0, 0)):
    """
    Returns:
        PIL.Image: The joined image.
    """

    images = [Image.open(path) for path in image_paths]
    n = len(images)
    if n == 0:
        raise ValueError("No images to join.")

    # Assume all images are of the same size
    tile_width, tile_height = images[0].size

    # Try to form as close to a square as possible
    # cols = int(ceil(sqrt(n)))
    # rows = int(ceil(n / cols))
    cols = 6
    rows = 1

    # If rectangular, try to distribute images so that as many rows as possible have the same length
    # If the images can't be distributed evenly, leave the last row shorter

    # Calculate size of the joined image
    join_width = cols * tile_width
    join_height = rows * tile_height

    new_img = Image.new("RGB", (join_width, join_height), color=bg_color)

    for idx, img in enumerate(images):
        row = idx // cols  # Which row am I in?
        col = idx % cols  # Which column in that row?
        x = col * tile_width  # Horizontal position
        y = row * tile_height  # Vertical position
        new_img.paste(img, (x, y))

    # Save to output path if given
    if output_path:
        new_img.save(output_path)
    return new_img


# Usage
if __name__ == "__main__":
    # maps = read_file("test.txt")
    # # print(maps)
    pixel_size = 8

    # for i, map_array in enumerate(maps):
    #     output_path = f"tile{i}_x{pixel_size}.png"
    #     render_map_to_image(
    #         map_array, pixel_size=pixel_size, output_path=output_path
    #     )

    image_paths = [f"tile{i}_x{pixel_size}.png" for i in range(6)]
    join_images(image_paths, output_path="joined.png")
