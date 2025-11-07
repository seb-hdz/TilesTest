"""Scene manager for handling scene transitions and management."""

import pygame as pg


class SceneManager:
    """Manages scene transitions and the active scene."""

    def __init__(self, initial_scene=None):
        """
        Initialize the scene manager.

        Args:
            initial_scene: The first scene to activate
        """
        self.scene_stack = []
        if initial_scene:
            self.push_scene(initial_scene)

    @property
    def current_scene(self):
        """Get the currently active scene."""
        return self.scene_stack[-1] if self.scene_stack else None

    def push_scene(self, scene):
        """
        Push a new scene onto the stack (pauses current scene).

        Args:
            scene: Scene instance to push
        """
        if self.current_scene:
            self.current_scene.on_exit()

        scene.scene_manager = self
        self.scene_stack.append(scene)
        scene.on_enter()

    def pop_scene(self):
        """Pop the current scene from the stack (resumes previous scene)."""
        if not self.scene_stack:
            return

        current = self.scene_stack.pop()
        current.on_exit()

        if self.current_scene:
            self.current_scene.on_enter()

    def change_scene(self, scene):
        """
        Replace the current scene with a new one.

        Args:
            scene: Scene instance to switch to
        """
        if self.scene_stack:
            old_scene = self.scene_stack.pop()
            old_scene.on_exit()

        scene.scene_manager = self
        self.scene_stack.append(scene)
        scene.on_enter()

    def handle_events(self, event):
        """
        Forward events to the current scene.

        Args:
            event: pygame event object
        """
        if self.current_scene:
            self.current_scene.handle_events(event)

    def update(self, dt):
        """
        Update the current scene.

        Args:
            dt: Delta time since last update (in seconds)
        """
        if self.current_scene:
            self.current_scene.update(dt)

    def render(self, screen):
        """
        Render the current scene.

        Args:
            screen: pygame Surface to render to
        """
        if self.current_scene:
            self.current_scene.render(screen)

