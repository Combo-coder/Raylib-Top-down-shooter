# Game data, constants and common imports
from raylib import *
from pyray import *
import math

# window
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 450
WINDOW_BORDER_TOP = 50
WINDOW_BORDER_BOTTOM = 15


# player constants
ROTATION_SPEED = 200
PLAYER_SPEED = 350



# calculate the player direction from actual rotation (radian)
def find_dir(rotation_deg):

    rotation_rad = math.radians(rotation_deg) # convert in rad before calculation

    #find new direction
    dir_x = math.cos(rotation_rad)
    dir_y = math.sin(rotation_rad)

    return Vector2(dir_x, dir_y)