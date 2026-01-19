from os.path import join
from settings import *
from player import Player
from laser import Laser


#Gameplay
class Game:
    def __init__(self):
        # background
        self.background = load_texture(join("assets", "background", "backgrounddetailed1.png"))
        
        #player
        self.player = Player(load_texture(join("assets", "shotgun", "idle", "survivor-idle_shotgun_0.png")))

        #player attack laser
        self.laser_texture = load_texture(join("assets", "laser", "laserGreen.png"))
        self.lasers = []
        


    #Game logic
    def run(self, dt):
        self.player.move(dt)
        if (is_key_pressed(KEY_SPACE)):
            self.lasers.append(self.player.shoot())
            print(len(self.lasers))
        for laser in self.lasers:
            laser.move(dt)
            # check if laser is off screen + max range after
            if (laser.pos.x < -LASER_MAX_RANGE or 
                laser.pos.x > WINDOW_WIDTH + LASER_MAX_RANGE or 
                laser.pos.y < -LASER_MAX_RANGE or 
                laser.pos.y > WINDOW_HEIGHT + LASER_MAX_RANGE ):
                self.lasers.remove(laser)
                print(len(self.lasers))


    # Game renderer
    def draw(self):
        draw_texture(self.background, 0, 0, WHITE)
        draw_texture(self.background, self.background.width, 0, WHITE)
        self.player.draw()
        for laser in self.lasers:
            laser.draw(self.laser_texture)