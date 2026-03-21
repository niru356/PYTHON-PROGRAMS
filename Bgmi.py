from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

# Initialize the game engine
app = Ursina()

# --- World Setup ---
# A simple grass floor
ground = Entity(model='plane', collider='box', scale=100, texture='grass', texture_scale=(10,10))

# Sky and lighting
sky = Sky()
EditorCamera(enabled=False) # Disable editor camera for FPS mode

# --- Player and Gun ---
# FirstPersonController handles WASD + Mouse Look automatically
player = FirstPersonController(model='cube', y=1, origin_y=-.5, color=color.orange)
player.gun = Entity(
    model='cube', 
    parent=camera, 
    position=(.5, -.25, .5), 
    scale=(.2, .2, 1), 
    origin_z=-.5, 
    color=color.dark_gray,
    on_cooldown=False
)

# Crosshair in the middle of the screen
crosshair = Entity(model='quad', color=color.white, scale=.01, parent=camera.ui)

# --- Enemy Logic ---
enemies = []
def spawn_enemy():
    for _ in range(10):
        e = Entity(
            model='cube', 
            color=color.red, 
            collider='box', 
            position=(random.uniform(-20, 20), 1, random.uniform(-20, 20)),
            scale=(1, 2, 1),
            hp=100
        )
        enemies.append(e)

spawn_enemy()

# --- Shooting Mechanics ---
def shoot():
    if not player.gun.on_cooldown:
        player.gun.on_cooldown = True
        # Muzzle flash effect
        player.gun.blink(color.yellow, duration=.1)
        
        # Raycasting: Check if the "bullet" hits an enemy
        if mouse.hovered_entity and mouse.hovered_entity in enemies:
            enemy = mouse.hovered_entity
            enemy.hp -= 50
            enemy.blink(color.white, duration=.1)
            
            if enemy.hp <= 0:
                enemies.remove(enemy)
                destroy(enemy)
        
        # Gun cooldown (0.2 seconds between shots)
        invoke(setattr, player.gun, 'on_cooldown', False, delay=.2)

# --- Update Loop ---
def update():
    if held_keys['left mouse']:
        shoot()
    
    # Simple 'Falling' check
    if player.y < -5:
        player.position = (0, 10, 0)

app.run()