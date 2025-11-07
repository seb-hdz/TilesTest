# Scene System Guide

Your pygame game already has a complete scene system! This guide explains how to use it.

## Overview

The scene system allows you to organize your game into separate screens/levels:

- **Menu screens** (main menu, settings, etc.)
- **Game levels** (different levels or game states)
- **Overlay scenes** (pause menus, inventory, etc.)

## Architecture

### Core Components

1. **`Scene` (Base Class)** - All scenes inherit from this abstract class
2. **`SceneManager`** - Manages scene transitions and the active scene
3. **Scene Stack** - Allows scenes to be layered (e.g., pause menu over game)

### Scene Methods

Every scene must implement:

- `handle_events(event)` - Handle pygame events
- `update(dt)` - Update scene logic (dt = delta time in seconds)
- `render(screen)` - Draw the scene to the screen

Optional lifecycle methods:

- `on_enter()` - Called when scene becomes active
- `on_exit()` - Called when scene is deactivated

## Scene Manager Methods

### `change_scene(scene)`

Replaces the current scene with a new one. The old scene is completely removed.

```python
from scenes.menu_scene import MenuScene
from scenes.game_scene import GameScene

# Switch from menu to game
game_scene = GameScene(scene_manager=self.scene_manager)
self.scene_manager.change_scene(game_scene)
```

### `push_scene(scene)`

Pushes a new scene on top of the current one. The current scene is paused but remains in memory.

**Perfect for:**

- Pause menus (game continues underneath)
- Inventory screens
- Dialog boxes
- Settings menus

```python
from scenes.pause_scene import PauseScene

# Pause the game (game scene stays in memory)
pause_scene = PauseScene(scene_manager=self.scene_manager)
self.scene_manager.push_scene(pause_scene)
```

### `pop_scene()`

Removes the current scene and resumes the previous one.

```python
# Resume the game (removes pause menu)
self.scene_manager.pop_scene()
```

## Example: Creating a New Scene

Here's how to create a new scene (e.g., a settings screen):

```python
"""Settings scene for game configuration."""

import pygame as pg
from scenes.base_scene import Scene

class SettingsScene(Scene):
    """Settings menu scene."""

    def __init__(self, scene_manager=None):
        super().__init__(scene_manager)
        self.font = None

    def on_enter(self):
        """Called when entering the settings scene."""
        self.font = pg.font.Font("Geo-Regular.ttf", 24)

    def handle_events(self, event):
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                # Return to previous scene
                self.scene_manager.pop_scene()

    def update(self, dt):
        # Update settings logic here
        pass

    def render(self, screen):
        screen.fill((30, 30, 30))

        if self.font:
            title = self.font.render("Settings", True, (255, 255, 255))
            screen.blit(title, (50, 50))

    def on_exit(self):
        """Called when leaving the settings scene."""
        pass
```

## Example Usage Patterns

### Pattern 1: Menu → Game

```python
# In MenuScene.handle_events()
if event.key == pg.K_RETURN:
    from scenes.game_scene import GameScene
    game_scene = GameScene(scene_manager=self.scene_manager)
    self.scene_manager.change_scene(game_scene)  # Replace menu with game
```

### Pattern 2: Game → Pause Menu

```python
# In GameScene.handle_events()
if event.key == pg.K_ESCAPE:
    from scenes.pause_scene import PauseScene
    pause_scene = PauseScene(scene_manager=self.scene_manager)
    self.scene_manager.push_scene(pause_scene)  # Pause game, show menu
```

### Pattern 3: Pause Menu → Resume Game

```python
# In PauseScene.handle_events()
if event.key == pg.K_ESCAPE:
    self.scene_manager.pop_scene()  # Remove pause, resume game
```

### Pattern 4: Level Progression

```python
# In GameScene, when level is complete
def complete_level(self):
    from scenes.level_complete_scene import LevelCompleteScene
    next_scene = LevelCompleteScene(scene_manager=self.scene_manager)
    self.scene_manager.change_scene(next_scene)
```

## Current Scene Examples

### MenuScene

- Main menu with navigation
- Use arrow keys to select options
- Press ENTER to select

### GameScene

- Your main game world
- Press ESC or P to pause
- Press Ctrl/Cmd+S to save

### PauseScene

- Overlays on top of the game
- Press ESC or P to resume
- Game state is preserved underneath

## Tips

1. **Use `change_scene()` for major transitions** (menu → game, level 1 → level 2)
2. **Use `push_scene()` for overlays** (pause, inventory, dialogs)
3. **Use `on_enter()` to initialize resources** (fonts, sounds, etc.)
4. **Use `on_exit()` to clean up** (save state, release resources)
5. **Import scenes inside methods** to avoid circular imports

## Starting Your Game

You can start with either a menu or directly with the game:

```python
# Option 1: Start with menu
from scenes import MenuScene
menu_scene = MenuScene(scene_manager=scene_manager)
scene_manager.change_scene(menu_scene)

# Option 2: Start directly with game
from scenes import GameScene
game_scene = GameScene(scene_manager=scene_manager)
scene_manager.change_scene(game_scene)
```
