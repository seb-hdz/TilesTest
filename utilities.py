import pygame as pg
import numpy as np


def world_to_offset_coords(wx: int, wy: int) -> list[tuple[int, int]]:
    """
    Convert world grid coordinates to the corresponding 2x2 block in offset grid.

    Args:
        wx, wy: World grid coordinates

    Returns:
        List of 4 offset grid coordinates: [(top-left), (top-right), (bottom-left), (bottom-right)]
    """
    return [
        (wx - 1, wy - 1),  # Top-left
        (wx, wy - 1),  # Top-right
        (wx - 1, wy),  # Bottom-left
        (wx, wy),  # Bottom-right
    ]


def set_offset_block_for_world_tile(
    offset_grid: np.ndarray, wx: int, wy: int, block_values: np.ndarray
):
    """
    Set the 2x2 block in offset_grid corresponding to a world grid tile.

    Args:
        offset_grid: The offset grid array to modify
        wx, wy: World grid coordinates
        block_values: 2x2 numpy array of values to set
    """
    offset_coords = world_to_offset_coords(wx, wy)
    height, width = offset_grid.shape

    for idx, (ox, oy) in enumerate(offset_coords):
        if 0 <= ox < width and 0 <= oy < height:
            row = idx // 2
            col = idx % 2
            offset_grid[oy, ox] = block_values[row, col]
