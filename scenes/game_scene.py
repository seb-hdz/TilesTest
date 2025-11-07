"""Game scene containing the main world rendering and gameplay logic."""

import pygame as pg

from constants import MAP_HEIGHT, MAP_WIDTH, TILE_SIZE
from controller import Controller
from debug.render_texture_from_file import TileType, get_tile_color
from scenes.base_scene import Scene
from world import World, init_seed


class GameScene(Scene):
    """Main game scene that handles world rendering and gameplay."""

    def __init__(self, scene_manager=None):
        """
        Initialize the game scene.

        Args:
            scene_manager: Reference to the SceneManager for scene transitions
        """
        super().__init__(scene_manager)

        # Initialize tile textures
        self.tile_textures = self._create_tile_textures()

        # Initialize controller and world
        self.controller = Controller()
        self.world = World(controller=self.controller)
        self.seed_value = 0
        init_seed(self.seed_value)

        # Initialize font
        self.font = pg.font.Font("Geo-Regular.ttf", 12)

        # Generate initial world
        self.world.generate_world_grid()

    def _create_tile_textures(self) -> list[pg.Surface]:
        """Create tile textures matching TileType enum."""
        textures = []
        for tile_type in [
            TileType.EMPTY,
            TileType.GRASS,
            TileType.DIRT,
            TileType.WATER,
            TileType.SAND,
            TileType.STONE,
            TileType.SNOW,
            TileType.LAVA,
        ]:
            texture = pg.Surface((TILE_SIZE, TILE_SIZE))
            texture.fill(get_tile_color(tile_type))
            textures.append(texture)
        return textures

    def handle_events(self, event):
        """
        Handle pygame events for the game scene.

        Args:
            event: pygame event object
        """
        if event.type == pg.KEYDOWN:
            # Handle Ctrl+S (Windows/Linux) or Cmd+S (Mac) to save
            mods = pg.key.get_mods()
            if event.key == pg.K_s and (
                mods & pg.KMOD_CTRL or mods & pg.KMOD_META
            ):
                self.world.o_save_world_data()
            # Handle ESC or P to pause
            elif event.key == pg.K_ESCAPE:
                from scenes.pause_scene import PauseScene

                pause_scene = PauseScene(scene_manager=self.scene_manager)
                self.scene_manager.push_scene(pause_scene)

    def update(self, dt):
        """
        Update game scene logic.

        Args:
            dt: Delta time since last update (in seconds)
        """
        # Handle camera movement with WASD (continuous movement)
        keys_state = pg.key.get_pressed()
        mods_state = pg.key.get_mods()
        self.world.cfg.keys_handler(keys_state, mods_state)

        # Handle space key to regenerate world with new seed
        if keys_state[pg.K_SPACE]:
            self.seed_value += 1
            init_seed(self.seed_value)
            self.controller.should_generate_world_grid = True

        # Generate world grid if flag is set
        if self.controller.should_generate_world_grid:
            self.world.generate_world_grid()
            self.controller.should_generate_world_grid = False

    def render(self, screen):
        """
        Render the game scene.

        Args:
            screen: pygame Surface to render to
        """
        # Fill background
        screen.fill((173, 216, 255))

        # Render world tiles
        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                tile_index = int(self.world.world_grid[y, x])
                tile_texture = self.tile_textures[tile_index]
                screen.blit(tile_texture, (x * TILE_SIZE, y * TILE_SIZE))

        # Render camera info
        cam_info = self.font.render(
            f"Scale: {self.world.cfg.scale:.2f} | Detail: {self.world.cfg.detail}",
            True,
            (0, 0, 0),
        )
        screen.blit(cam_info, (10, 10))

    def on_enter(self):
        """Called when the game scene becomes active."""
        pass

    def on_exit(self):
        """Called when the game scene is deactivated."""
        pass
