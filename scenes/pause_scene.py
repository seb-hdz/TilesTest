"""Pause scene that overlays on top of the game scene."""

import pygame as pg

from scenes.base_scene import Scene


class PauseScene(Scene):
    """Pause menu scene that overlays the game."""

    def __init__(self, scene_manager=None):
        """
        Initialize the pause scene.

        Args:
            scene_manager: Reference to the SceneManager for scene transitions
        """
        super().__init__(scene_manager)
        self.font_large = None
        self.font_medium = None
        self.overlay = None

    def on_enter(self):
        """Called when the pause scene becomes active."""
        # Initialize fonts when entering the scene
        self.font_large = pg.font.Font("Geo-Regular.ttf", 48)
        self.font_medium = pg.font.Font("Geo-Regular.ttf", 24)

    def handle_events(self, event):
        """
        Handle pygame events for the pause scene.

        Args:
            event: pygame event object
        """
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                # Pop this scene to return to the game
                self.scene_manager.pop_scene()

    def update(self, dt):
        """
        Update pause scene logic.

        Args:
            dt: Delta time since last update (in seconds)
        """
        # Pause scene doesn't need updates
        pass

    def render(self, screen):
        """
        Render the pause scene with a semi-transparent overlay.

        Args:
            screen: pygame Surface to render to
        """
        # Create semi-transparent overlay
        if self.overlay is None or self.overlay.get_size() != screen.get_size():
            self.overlay = pg.Surface(screen.get_size())
            self.overlay.set_alpha(180)  # Semi-transparent
            self.overlay.fill((0, 0, 0))

        # Draw overlay
        screen.blit(self.overlay, (0, 0))

        # Render pause text
        if self.font_large:
            pause_text = self.font_large.render("PAUSED", True, (255, 255, 255))
            pause_rect = pause_text.get_rect(
                center=(screen.get_width() // 2, screen.get_height() // 2)
            )
            screen.blit(pause_text, pause_rect)

        # Render instructions
        if self.font_medium:
            instructions = self.font_medium.render(
                "Press ESC to resume", True, (200, 200, 200)
            )
            instructions_rect = instructions.get_rect(
                center=(screen.get_width() // 2, screen.get_height() // 2 + 60)
            )
            screen.blit(instructions, instructions_rect)

    def on_exit(self):
        """Called when the pause scene is deactivated."""
        pass
