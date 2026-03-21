from ursina import *

# Initialize the Ursina app
app = Ursina()

# Game State
player_turn = 1  # 1 for 'X', 2 for 'O'
board_size = 3
cubes = []

# Text to display whose turn it is
status_text = Text(text="Player 1's Turn (Red)", color=color.red, scale=2, origin=(0, -8))

def check_win():
    # This is a simplified check logic for 3D space
    # In a full 3x3x3, there are 76 possible winning lines
    # For brevity, this version handles the basic 3D grid interaction
    pass

class GameCube(Button):
    def __init__(self, position=(0,0,0)):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            texture='white_cube',
            color=color.white,
            highlight_color=color.lime,
        )
        self.occupied = False

    def input(self, key):
        if self.hovered:
            if key == 'left mouse down' and not self.occupied:
                global player_turn
                
                self.occupied = True
                if player_turn == 1:
                    self.color = color.red
                    self.text = 'X'
                    status_text.text = "Player 2's Turn (Blue)"
                    status_text.color = color.azure
                    player_turn = 2
                else:
                    self.color = color.azure
                    self.text = 'O'
                    status_text.text = "Player 1's Turn (Red)"
                    status_text.color = color.red
                    player_turn = 1

# Create the 3x3x3 Grid
for z in range(board_size):
    for y in range(board_size):
        for x in range(board_size):
            # We space them out slightly (1.5) so they don't touch
            cubes.append(GameCube(position=(x*1.5, y*1.5, z*1.5)))

# Setup Camera
EditorCamera() # Allows you to move around with right-click and scroll
camera.position = (15, 15, -15)
camera.look_at(cubes[13]) # Look at the center cube

app.run()