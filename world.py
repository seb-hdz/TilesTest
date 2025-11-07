from os import path
import json

import numpy as np
import opensimplex as o
from perlin_noise import PerlinNoise
import pygame as pg

from constants import MAP_HEIGHT, MAP_WIDTH
from controller import Controller
from debug.render_texture_from_file import TileType


class World:
    def __init__(self, controller=None):
        self.seed_value = 0
        init_seed(self.seed_value)
        self.cfg = WorldConfig(controller=controller or Controller())
        self.ctrl = controller or Controller()

        self.world_grid = np.zeros((MAP_HEIGHT, MAP_WIDTH), dtype=np.uint8)

        # noise generation grid
        self.noise_grid_x, self.noise_grid_y = np.meshgrid(
            np.arange(MAP_WIDTH),
            np.arange(MAP_HEIGHT),
            indexing="ij",
        )
        self.noise_values = np.zeros((MAP_HEIGHT, MAP_WIDTH))

    def generate_world_grid(
        self,
        scale: float = None,
        detail: float = None,
        offset_x: float = None,
        offset_y: float = None,
    ):
        _scale = scale or self.cfg.scale
        _detail = detail or self.cfg.detail
        _offset_x = offset_x or self.cfg.x_offset
        _offset_y = offset_y or self.cfg.y_offset

        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                noise_value = noise_2d(
                    x=self.noise_grid_x[y, x],
                    y=self.noise_grid_y[y, x],
                    scale=_scale,
                    detail=_detail,
                    offset_x=_offset_x,
                    offset_y=_offset_y,
                )
                self.noise_values[y, x] = noise_value
                tile_type = noise_to_tile_type(noise_value)
                print(
                    f"(noise: {noise_value:.2f}) Tile type: {TileType(tile_type).name} at ({x}, {y})"
                )
                self.world_grid[y, x] = tile_type

    # TODO: improve naming of this function
    def o_save_world_data(self):
        save_world_data(
            self.world_grid, self.noise_values, self.cfg, self.seed_value
        )


class WorldConfig:
    def __init__(self, x_offset=0, y_offset=0, scale=0.1, controller=None):
        self.x_offset = x_offset
        self.y_offset = y_offset
        self.scale = scale
        self.detail = 3
        self.controller = controller

        self.keys_handler_steps = {
            "movement": 1,
            "scale": 0.001,
            "detail": 1,
        }

    def movement_handler(self, keys):
        step = self.keys_handler_steps["movement"]
        if keys[pg.K_w]:
            _y = self.y_offset - step
            self.y_offset = _y
            if self.controller is not None:
                self.controller.should_generate_world_grid = True
        if keys[pg.K_s]:
            _y = self.y_offset + step
            self.y_offset = _y
            if self.controller is not None:
                self.controller.should_generate_world_grid = True
        if keys[pg.K_a]:
            _x = self.x_offset - step
            self.x_offset = _x
            if self.controller is not None:
                self.controller.should_generate_world_grid = True
        if keys[pg.K_d]:
            _x = self.x_offset + step
            self.x_offset = _x
            if self.controller is not None:
                self.controller.should_generate_world_grid = True

    def scale_handler(self, keys):
        step = self.keys_handler_steps["scale"]
        if keys[pg.K_q]:
            _scale = max(self.scale - step, 0.01)
            self.scale = _scale
            if self.controller is not None:
                self.controller.should_generate_world_grid = True
        if keys[pg.K_e]:
            _scale = min(self.scale + step, 1.0)
            self.scale = _scale
            if self.controller is not None:
                self.controller.should_generate_world_grid = True

    def detail_handler(self, keys):
        step = self.keys_handler_steps["detail"]
        if keys[pg.K_p]:
            _detail = self.detail + step
            self.detail = _detail
            if self.controller is not None:
                self.controller.should_generate_world_grid = True
        if keys[pg.K_o]:
            _detail = self.detail - step
            self.detail = _detail
            if self.controller is not None:
                self.controller.should_generate_world_grid = True

    def keys_handler(self, keys, mods):
        if mods & pg.KMOD_CTRL or mods & pg.KMOD_META:
            return
        self.movement_handler(keys)
        self.scale_handler(keys)
        self.detail_handler(keys)


# utilities and functions
def init_seed(value=None):
    if value is not None:
        o.seed(value)
    else:
        o.seed()


def clamp(value, min_value, max_value):
    return max(min_value, min(value, max_value))


def remap_interval(value, from_1, from_2, to_1=0.0, to_2=1.0):
    # Prevent division by zero
    if from_2 == from_1:
        raise ValueError("interval from is invalid: cannot be equal")

    scaled = (value - from_1) / (from_2 - from_1)
    remapped = to_1 + scaled * (to_2 - to_1)
    return remapped


def perlin_noise_2d(x, y, scale=0.1, detail=3):
    perlin = PerlinNoise(detail, o.get_seed())
    noise = perlin.noise(coordinates=(x * scale, y * scale))
    return remap_interval(noise, -1, 1, 0.0, 1.0)
    # return noise
    # return clamp(noise, 0.0, 1.0)


def noise_2d(x, y, scale=0.1, detail=3, offset_x=0, offset_y=0):
    x_noise = x * scale + offset_x
    y_noise = y * scale + offset_y
    base = o.noise2(x_noise, y_noise)
    _detail = o.noise2(x_noise * detail, y_noise * detail)
    o_noise = base + _detail
    # interval_offset = detail / 10
    # return remap_interval(o_noise, -1, 1, 0.0, 1.0)
    return clamp(_detail, 0.0, 1.0)


def noise_to_tile_type(noise_value: float) -> int:
    tile_type = None
    if noise_value < 0.3:
        tile_type = TileType.GRASS.value
    elif noise_value < 0.5:
        tile_type = TileType.DIRT.value
    elif noise_value < 0.7:
        tile_type = TileType.WATER.value
    elif noise_value < 0.8:
        tile_type = TileType.STONE.value
    elif noise_value < 0.9:
        tile_type = TileType.SNOW.value
    elif noise_value < 1.0:
        tile_type = TileType.LAVA.value
    else:
        tile_type = TileType.EMPTY.value
    if tile_type is None:
        raise ValueError(f"Invalid noise value: {noise_value}")
    return int(f"{tile_type}")


def get_next_available_filename(base_name, extension):
    """Find the next available filename with incrementing suffix.
    The first element starts with suffix _0."""
    suffix = 0
    while True:
        filename = f"{base_name}_{suffix}.{extension}"
        if not path.exists(filename):
            return filename
        suffix += 1


def save_world_data(world_grid, noise_values, world_config, seed_value):
    """Save world_grid, noise_values, and world_config parameters to files."""
    # Find available filenames
    world_grid_file = get_next_available_filename("world_grid", "npy")
    noise_values_file = get_next_available_filename("noise_values", "npy")
    world_config_params_file = get_next_available_filename(
        "world_config_params", "json"
    )

    # Save numpy arrays
    np.save(world_grid_file, world_grid)
    np.save(noise_values_file, noise_values)

    # Save world_config parameters as JSON
    world_config_params = {
        "seed": str(seed_value),
        "scale": str(world_config.scale),
        "detail": str(world_config.detail),
        "offset_x": str(world_config.x_offset),
        "offset_y": str(world_config.y_offset),
    }

    with open(world_config_params_file, "w") as f:
        json.dump(world_config_params, f, indent=2)

    print(f"Saved world data:")
    print(f"  - {world_grid_file}")
    print(f"  - {noise_values_file}")
    print(f"  - {world_config_params_file}")
