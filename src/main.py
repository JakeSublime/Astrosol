from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

window.title = 'Astrosol'
window.borderless = False
window.exit_button.visible = False
window.fullscreen = False

# Simple ground
ground = Entity(
    model='plane',
    scale=100,
    texture='white_cube',
    texture_scale=(100, 100),
    collider='box',
    color=color.rgb(80, 80, 90)
)

# A few test voxels
for x in range(3):
    for z in range(3):
        Entity(
            model='cube',
            position=(x, 0.5, z),
            texture='white_cube',
            color=color.hsv(x * 40, 0.7, 0.9),
            collider='box'
        )

player = FirstPersonController(
    position=(0, 2, -5),
    speed=5,
    jump_height=2
)

def input(key):
    if key == 'escape':
        application.quit()

app.run()