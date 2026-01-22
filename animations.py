# All sprites animations is here
from settings import *
from os.path import join

class Animation:
    def __init__(self):
        self.enemy_anim = []
        self.explosion_anim = []

    def load_texture_assets(self):
        for i in range(ENEMY_ANIM_NUMBER):
            self.enemy_anim.append(load_texture(join('assets', 'tds_zombie', 'move', f'skeleton-move_{i}.png')))



        for i in range(EXPLOSION_ANIM_NUMBER):
            self.explosion_anim.append(load_texture(join('assets', 'explosion', f'explosion_{i + 1}.png')))
