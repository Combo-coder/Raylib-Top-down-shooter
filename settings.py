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
PLAYER_WEAPON_OFFSET_Y = 18 # weapon is not centered on the player's sprite

# lazer data
LASER_SPEED = 500
FIRE_SPACE = 20
LASER_MAX_RANGE = 300 # 300px after going off screen

# calculate the player direction from actual rotation (radian)
def find_dir(rotation_deg):

    rotation_rad = math.radians(rotation_deg) # convert in rad before calculation

    #find new direction
    dir_x = math.cos(rotation_rad)
    dir_y = math.sin(rotation_rad)

    return Vector2(dir_x, dir_y)