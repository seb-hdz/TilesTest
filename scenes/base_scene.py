"""Base scene class that all scenes must inherit from."""

from abc import ABC, abstractmethod


class Scene(ABC):
    """Abstract base class for all game scenes."""

    def __init__(self, scene_manager=None):
        """
        Initialize the scene.

        Args:
            scene_manager: Reference to the SceneManager for scene transitions
        """
        self.scene_manager = scene_manager

    @abstractmethod
    def handle_events(self, event):
        """
        Handle pygame events for this scene.

        Args:
            event: pygame event object
        """
        pass

    @abstractmethod
    def update(self, dt):
        """
        Update scene logic.

        Args:
            dt: Delta time since last update (in seconds)
        """
        pass

    @abstractmethod
    def render(self, screen):
        """
        Render the scene to the screen.

        Args:
            screen: pygame Surface to render to
        """
        pass

    def on_enter(self):
        """Called when the scene becomes active."""
        pass

    def on_exit(self):
        """Called when the scene is deactivated."""
        pass

