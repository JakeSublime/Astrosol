from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from voxel_world import VoxelWorld
import random

app = Ursina()

window.title = 'Astrosol'
window.borderless = False
window.exit_button.visible = False

ground = Entity(
    model='plane',
    scale=100,
    texture='white_cube',
    texture_scale=(100, 100),
    collider='box',
    color=color.rgb(40, 40, 50)
)

world = VoxelWorld()

# Clear, evenly colored platform
for x in range(-4, 5):
    for z in range(-4, 5):
        world.place_voxel((x, 0, z), color=color.hsv(random.uniform(0, 360), 0.65, 0.95))

player = FirstPersonController(
    position=(0, 3, -10),
    speed=5,
    jump_height=2
)

def input(key):
    if key == 'escape':
        application.quit()

    hovered = mouse.hovered_entity

    if key == 'left mouse down' and hovered and hovered != ground:
        place_pos = hovered.position + mouse.normal
        world.place_voxel(place_pos, color=color.hsv(random.uniform(0, 360), 0.65, 0.95))

    if key == 'right mouse down' and hovered and hovered != ground:
        world.destroy_voxel(hovered.position)

app.run()