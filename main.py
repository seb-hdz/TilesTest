import sys

import pygame as pg

from scenes import SceneManager, MenuScene


pg.init()

screen = pg.display.set_mode((1280, 720))
pg.display.set_caption("Simulator")

clock = pg.time.Clock()

# Create scene manager and set initial scene
scene_manager = SceneManager()
menu_scene = MenuScene(scene_manager=scene_manager)
scene_manager.change_scene(menu_scene)

running = True

while running:
    # Calculate delta time
    dt = clock.tick(60) / 1000.0  # Convert milliseconds to seconds

    # Handle events
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        else:
            scene_manager.handle_events(event)

    # Update current scene
    scene_manager.update(dt)

    # Render current scene
    scene_manager.render(screen)

    pg.display.flip()

pg.quit()
sys.exit()
