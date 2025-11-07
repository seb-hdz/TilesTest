import sys

import pygame as pg

from constants import MAP_HEIGHT, MAP_WIDTH, TILE_SIZE
from controller import Controller
from debug.render_texture_from_file import TileType, get_tile_color

from world import World


pg.init()

# temp pg generated texture for tile (matches TileType)
tile_0_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_0_texture.fill(get_tile_color(TileType.EMPTY))

tile_1_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_1_texture.fill(get_tile_color(TileType.GRASS))

tile_2_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_2_texture.fill(get_tile_color(TileType.DIRT))

tile_3_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_3_texture.fill(get_tile_color(TileType.WATER))

tile_4_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_4_texture.fill(get_tile_color(TileType.SAND))

tile_5_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_5_texture.fill(get_tile_color(TileType.STONE))

tile_6_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_6_texture.fill(get_tile_color(TileType.SNOW))

tile_7_texture = pg.Surface((TILE_SIZE, TILE_SIZE))
tile_7_texture.fill(get_tile_color(TileType.LAVA))

tile_textures = [
    tile_0_texture,
    tile_1_texture,
    tile_2_texture,
    tile_3_texture,
    tile_4_texture,
    tile_5_texture,
    tile_6_texture,
    tile_7_texture,
]

screen = pg.display.set_mode((1280, 720))
pg.display.set_caption("Simulator")

clock = pg.time.Clock()

running = True

font = pg.font.Font("Geo-Regular.ttf", 12)

controller = Controller()


# for coloring interporlation, apparently it is recommended to normalize the values of the noise
# between a min anx max because of thresholds above
# and then "lerp" the min and max color values of the tile type
# with the normalized noise value + a lerp adjustment value based on the tile type
# NOTE: this lerp refers to lerpColor, a function from p5.hjs
# this function is used to interpolate between 0 a 1, each corresponding to each color value. syntax goes like this:
# lerpColor(fromColor, toColor, interpolation)
# negative values are clamped to 0
# values greater than 1 are clamped to 1

world = World(controller=controller)

world.generate_world_grid()


while running:
    # Handle camera movement with WASD (continuous movement)
    keys_state = pg.key.get_pressed()
    mods_state = pg.key.get_mods()
    world.cfg.keys_handler(keys_state, mods_state)

    if keys_state[pg.K_SPACE]:
        seed_value += 1
        world.init_seed(seed_value)
        controller.should_generate_world_grid = True

    # Generate world grid if flag is set
    if controller.should_generate_world_grid:
        world.generate_world_grid()
        controller.should_generate_world_grid = False

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.KEYDOWN:
            # Handle Ctrl+S (Windows/Linux) or Cmd+S (Mac) to save
            mods = pg.key.get_mods()
            if event.key == pg.K_s and (
                mods & pg.KMOD_CTRL or mods & pg.KMOD_META
            ):
                world.o_save_world_data()

        screen.fill((173, 216, 255))

        font.render("Noise values", True, (0, 0, 0))
        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                tile_texture = tile_textures[world.world_grid[y, x]]
                screen.blit(tile_texture, (x * TILE_SIZE, y * TILE_SIZE))

        cam_info = font.render(
            f"Scale: {world.cfg.scale:.2f} | Detail: {world.cfg.detail}",
            True,
            (0, 0, 0),
        )
        screen.blit(cam_info, (10, 10))

        pg.display.flip()

    clock.tick(60)

pg.quit()
sys.exit()
