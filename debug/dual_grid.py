# def split_spritesheet(path: str, cols: int, rows: int = 1) -> list[pg.Surface]:
#     sheet = pg.image.load(path)
#     sheet_w, sheet_h = sheet.get_size()
#     sprite_w = sheet_w // cols
#     sprite_h = sheet_h // rows

#     sprites = []
#     for i in range(rows):
#         for j in range(cols):
#             x = j * sprite_w
#             y = i * sprite_h
#             rect = (x, y, sprite_w, sprite_h)
#             sprite = sheet.subsurface(rect)

#             sprites.append(sprite.copy())

#     return sprites


# def get_tile_neighbors_state(
#     grid: np.ndarray, y: int, x: int, default_value: int = 0
# ) -> list[int]:
#     """Get 4 adjacent neighbors safely."""
#     height, width = grid.shape
#     return [
#         grid[y - 1, x] if y > 0 else default_value,
#         grid[y + 1, x] if y < height - 1 else default_value,
#         grid[y, x - 1] if x > 0 else default_value,
#         grid[y, x + 1] if x < width - 1 else default_value,
#     ]

# def get_offset_block_for_world_tile(
#     offset_grid: np.ndarray,
#     wx: int,
#     wy: int,
#     default_value: int = 0,
# ) -> np.ndarray:
#     """
#     Get the 2x2 block from offset_grid corresponding to a world grid tile.

#     Args:
#         world_grid: The world grid array
#         offset_grid: The offset grid array
#         wx, wy: World grid coordinates
#         default_value: Value for out-of-bounds cells

#     Returns:
#         2x2 numpy array with offset grid values
#     """
#     offset_coords = world_to_offset_coords(wx, wy)
#     height, width = offset_grid.shape

#     block = np.zeros((2, 2), dtype=offset_grid.dtype)

#     for idx, (ox, oy) in enumerate(offset_coords):
#         if 0 <= ox < width and 0 <= oy < height:
#             row = idx // 2  # 0 or 1
#             col = idx % 2  # 0 or 1
#             block[row, col] = offset_grid[oy, ox]
#         else:
#             row = idx // 2
#             col = idx % 2
#             block[row, col] = default_value

#     return block

# def compute_offset_grid_from_world_grid(
#     world_grid: np.ndarray, offset_grid: np.ndarray
# ):
#     """
#     Compute offset grid values based on world grid neighbors.

#     For each world tile, the 2x2 offset block is determined by:
#     - The world tile's own state
#     - The states of its 4 neighbors (up, down, left, right)

#     Common pattern: each of the 4 offset cells corresponds to a corner/connection
#     between the world tile and its neighbors.
#     """
#     height, width = world_grid.shape

#     for wy in range(height):
#         for wx in range(width):
#             # Get current tile and neighbors
#             current = world_grid[wy, wx]
#             up = world_grid[wy - 1, wx] if wy > 0 else 0
#             down = world_grid[wy + 1, wx] if wy < height - 1 else 0
#             left = world_grid[wy, wx - 1] if wx > 0 else 0
#             right = world_grid[wy, wx + 1] if wx < width - 1 else 0

#             # Determine 2x2 block values based on neighbors
#             # Pattern: each corner represents a connection
#             # Top-left: connection to up+left, Top-right: connection to up+right
#             # Bottom-left: connection to down+left, Bottom-right: connection to down+right
#             block = np.array(
#                 [
#                     [
#                         1 if (up or left or current) else 0,  # Top-left
#                         1 if (up or right or current) else 0,
#                     ],  # Top-right
#                     [
#                         1 if (down or left or current) else 0,  # Bottom-left
#                         1 if (down or right or current) else 0,
#                     ],  # Bottom-right
#                 ],
#                 dtype=offset_grid.dtype,
#             )

#             # Alternative: more sophisticated logic
#             # block = np.array([
#             #     [1 if (up and left) or current else 0,
#             #      1 if (up and right) or current else 0],
#             #     [1 if (down and left) or current else 0,
#             #      1 if (down and right) or current else 0]
#             # ])

#             set_offset_block_for_world_tile(offset_grid, wx, wy, block)


# def visualize_dual_grid_mapping(wx: int, wy: int):
#     """
#     Visualize the coordinate mapping for debugging.

#     Example output:
#     World tile (1, 1) maps to offset grid block:
#       (-1, -1)  (-1, 0)  (0, -1)  (0, 0)   <- Top row
#       (-1, 0)   (-1, 1)  (0, 0)   (0, 1)   <- Bottom row
#     """
#     coords = world_to_offset_coords(wx, wy)
#     print(f"World tile ({wx}, {wy}) maps to offset grid block:")
#     print(f"  Top-left:    {coords[0]}")
#     print(f"  Top-right:   {coords[1]}")
#     print(f"  Bottom-left: {coords[2]}")
#     print(f"  Bottom-right: {coords[3]}")
#     print(f"  As 2x2 block:")
#     print(f"    [{coords[0]}  {coords[1]}]")
#     print(f"    [{coords[2]}  {coords[3]}]")
