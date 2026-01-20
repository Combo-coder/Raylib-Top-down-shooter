from settings import *
class Laser:
    #init data for the laser
    def __init__(self, pos, direction, rotation):
        self.pos = pos
        self.rotation = rotation - 90 #  90 is the player default rotation
        self.dir = direction


    # laser update method
    def move( self, dt):
        self.pos.x += self.dir.x * LASER_SPEED * dt
        self.pos.y += self.dir.y * LASER_SPEED * dt


    #laser draw method
    def draw(self, texture):

        #draw_texture_pro allow us to resize a sprite and define origin for rotation
        # draw_rectangle(int(self.pos.x - texture.width // 2), int(self.pos.y - texture.height // 2), texture.width, texture.height, RED),
        draw_texture_pro(texture, Rectangle(0, 0, texture.width, texture.height),
                         Rectangle(self.pos.x, self.pos.y, texture.width, texture.height),
                         Vector2(texture.width / 2, texture.height / 2),
                         self.rotation, WHITE)
        