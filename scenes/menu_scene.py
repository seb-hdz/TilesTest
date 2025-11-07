"""Menu scene for the main menu screen."""

import pygame as pg

from scenes.base_scene import Scene


class MenuScene(Scene):
    """Main menu scene with navigation options."""

    def __init__(self, scene_manager=None):
        """
        Initialize the menu scene.

        Args:
            scene_manager: Reference to the SceneManager for scene transitions
        """
        super().__init__(scene_manager)
        self.font_large = None
        self.font_medium = None
        self.selected_option = 0
        self.options = ["Start Game", "Settings", "Quit"]

    def on_enter(self):
        """Called when the menu scene becomes active."""
        # Initialize fonts when entering the scene
        self.font_large = pg.font.Font("Geo-Regular.ttf", 48)
        self.font_medium = pg.font.Font("Geo-Regular.ttf", 32)

    def handle_events(self, event):
        """
        Handle pygame events for the menu scene.

        Args:
            event: pygame event object
        """
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_UP:
                self.selected_option = (self.selected_option - 1) % len(
                    self.options
                )
            elif event.key == pg.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(
                    self.options
                )
            elif event.key == pg.K_RETURN or event.key == pg.K_SPACE:
                self._select_option()

    def _select_option(self):
        """Handle option selection."""
        if self.selected_option == 0:  # Start Game
            # Import here to avoid circular imports
            from scenes.game_scene import GameScene

            game_scene = GameScene(scene_manager=self.scene_manager)
            self.scene_manager.change_scene(game_scene)
        elif self.selected_option == 1:  # Settings
            # You could create a SettingsScene here
            pass
        elif self.selected_option == 2:  # Quit
            pg.event.post(pg.event.Event(pg.QUIT))

    def update(self, dt):
        """
        Update menu scene logic.

        Args:
            dt: Delta time since last update (in seconds)
        """
        # Menu animations or other updates can go here
        pass

    def render(self, screen):
        """
        Render the menu scene.

        Args:
            screen: pygame Surface to render to
        """
        # Fill background
        screen.fill((20, 20, 40))

        # Render title
        if self.font_large:
            title = self.font_large.render(
                "Game Simulator", True, (255, 255, 255)
            )
            title_rect = title.get_rect(center=(screen.get_width() // 2, 150))
            screen.blit(title, title_rect)

        # Render menu options
        if self.font_medium:
            start_y = 300
            for i, option in enumerate(self.options):
                color = (
                    (255, 255, 0)
                    if i == self.selected_option
                    else (200, 200, 200)
                )
                text = self.font_medium.render(option, True, color)
                text_rect = text.get_rect(
                    center=(screen.get_width() // 2, start_y + i * 60)
                )
                screen.blit(text, text_rect)

        # Render instructions
        if self.font_medium:
            instructions = self.font_medium.render(
                "Use UP/DOWN arrows and ENTER to select", True, (150, 150, 150)
            )
            instructions_rect = instructions.get_rect(
                center=(screen.get_width() // 2, screen.get_height() - 100)
            )
            screen.blit(instructions, instructions_rect)

    def on_exit(self):
        """Called when the menu scene is deactivated."""
        pass
