# All sprites animations is here
from settings import *
from os.path import join

class Animation:
    def __init__(self):
        self.enemy_anim = []
        self.explosion_anim = []
        self.player_anim = {
            'idle': [],
            'move' : [],
            'shoot': []
        }

    def load_texture_assets(self):
        # enemy animation texture
        for i in range(ENEMY_ANIM_NUMBER):
            self.enemy_anim.append(load_texture(join('assets', 'tds_zombie', 'move', f'skeleton-move_{i}.png')))


        # explosion animation
        for i in range(EXPLOSION_ANIM_NUMBER):
            self.explosion_anim.append(load_texture(join('assets', 'explosion', f'explosion_{i + 1}.png')))

        # player animations
        #idle
        for i in range(PLAYER_IDLE_ANIM):
            self.player_anim['idle'].append(load_texture(join('assets', 'shotgun', 'idle', 
                                                                f'survivor-idle_shotgun_{i}.png')))
        # player move
        for i in range(PLAYER_MOVE_ANIM):
            self.player_anim['move'].append(load_texture(join('assets', 'shotgun', 'move', 
                                                                f'survivor-move_shotgun_{i}.png')))
