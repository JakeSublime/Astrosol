from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from voxel_world import VoxelWorld
from terrain_generator import TerrainGenerator
import random

CHUNK_RADIUS = 3  # Number of chunks to generate in each direction from the origin

app = Ursina()

window.title = 'Astrosol'
window.borderless = False
window.exit_button.visible = False

world = VoxelWorld()
generator = TerrainGenerator(base_height=32)

for cx in range(-CHUNK_RADIUS, CHUNK_RADIUS + 1):
    for cz in range(-CHUNK_RADIUS, CHUNK_RADIUS + 1):
        world.generate_chunk(cx, cz, generator)

spawn_x, spawn_z = 8, 8
spawn_y = generator.get_height(spawn_x, spawn_z) + 2
player = FirstPersonController(position=(spawn_x, spawn_y, spawn_z), speed=5, jump_height=2)

def input(key):
    if key == 'escape':
        application.quit()

    hovered = mouse.hovered_entity
    if key == 'left mouse down' and hovered:
        place_pos = hovered.position + mouse.normal
        world.place_voxel(place_pos, color=color.hsv(random.uniform(0, 360), 0.6, 0.9))

    if key == 'right mouse down' and hovered:
        world.destroy_voxel(hovered.position)

app.run()