# Game data, constants and common imports
from raylib import *
from pyray import *
import math
import random


# window
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 450
WINDOW_BORDER_TOP = 50
WINDOW_BORDER_BOTTOM = 15

#colors
COMMAND_COLOR = (200, 200, 200, 255)
START_COLOR = (50, 205, 50, 225)
MENU_BG_COLOR = (20, 30, 50, 225)


# player constants
ROTATION_SPEED = 200
PLAYER_SPEED = 200
PLAYER_WEAPON_OFFSET_Y = 18 # weapon is not centered on the player's sprite
PLAYER_HEALING_POINT = 5
PLAYER_MAX_HEALTH_FOR_HEALING = 95


# Enemy Constants
ENEMY_SPEED = random.randint(70, 110)
MIN_DISTANCE = 1.1 # distance between enemies
DISTANCE_FROM_PLAYER = 5
ENEMY_WAVE_TIMER = 5
ENEMIES_PER_WAVE = 4
SPAWN_MARGIN = 500 # off screen max range position where enemies appear
MAX_LEVEL = 10
ENEMY_DAMAGE = 15

#animation texture number
ENEMY_ANIM_NUMBER = 17
EXPLOSION_ANIM_NUMBER = 10

PLAYER_IDLE_ANIM = 20
PLAYER_MOVE_ANIM = 20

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


#calculate the rotation from the direction between player and the enemy
def enemy_rotation_to_player(direction):
    rad_rotation_angle = math.atan2(direction.y, direction.x)
    return math.degrees(rad_rotation_angle)