from os.path import join
from settings import *
from player import Player


#Gameplay
class Game:
    def __init__(self):
        # background
        self.background = load_texture(join("assets", "background", "backgrounddetailed1.png"))
        
        #player
        self.player = Player(load_texture(join("assets", "shotgun", "idle", "survivor-idle_shotgun_0.png")))



    #Game logic
    def run(self, dt):
        self.player.move(dt)

    # Game renderer
    def draw(self):
        draw_texture(self.background, 0, 0, WHITE)
        draw_texture(self.background, self.background.width, 0, WHITE)
        self.player.draw()