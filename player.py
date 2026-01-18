from settings import *
class Player:
    def __init__(self, texture : Texture):
        # load player data
        self.texture = texture
        self.pos = Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2) # center of screen

        # part of the texture to draw(entire texture here)
        self.rectSrc = Rectangle(0, 0, self.texture.width, self.texture.height)

        # Rect where to place the texture from srcRect(width and height to resize the original texture)
        self.rectDest = Rectangle(self.pos.x, self.pos.y, self.texture.width/3, self.texture.height/3)

        self.origin = Vector2( self.texture.width / 6, self.texture.height / 6) #origin center
        self.dir = Vector2(1, 0)
        self.rotation = 0


    def border_collide(self, axis):
        #vertical collision
        if axis == 'vertical':
            if self.pos.x <= WINDOW_BORDER_TOP:
                self.pos.x = WINDOW_BORDER_TOP
            elif self.pos.x >= WINDOW_WIDTH - self.rectDest.width / 3 - WINDOW_BORDER_BOTTOM:
                self.pos.x = WINDOW_WIDTH - self.rectDest.width / 3 -WINDOW_BORDER_BOTTOM

        #horizontal collision
        if axis == 'horizontal':
            if self.pos.y <= WINDOW_BORDER_TOP:
                self.pos.y = WINDOW_BORDER_TOP
            elif self.pos.y >= WINDOW_HEIGHT - self.rectDest.height / 3 - WINDOW_BORDER_BOTTOM:
                self.pos.y = WINDOW_HEIGHT - self.rectDest.height / 3 - WINDOW_BORDER_BOTTOM



    def move(self, dt):
        #moving in the front
        if is_key_down(KEY_UP):
            self.pos.x += self.dir.x * PLAYER_SPEED * dt
            self.border_collide('vertical')


            self.pos.y += self.dir.y * PLAYER_SPEED * dt
            self.border_collide('horizontal')


        #moving backward
        elif is_key_down(KEY_DOWN):
            self.pos.x -= self.dir.x * PLAYER_SPEED * dt
            self.border_collide('vertical')

            self.pos.y -= self.dir.y * PLAYER_SPEED * dt
            self.border_collide('horizontal')

         #rotate to the left
        if is_key_down(KEY_LEFT):
            self.rotation -= ROTATION_SPEED * dt
            self.dir = find_dir(self.rotation)

        #rotate to the right
        elif is_key_down(KEY_RIGHT):
            self.rotation += ROTATION_SPEED * dt
            self.dir = find_dir(self.rotation)

        else:
            self.rotation += 0

        #update the destRect to match the player pos
        self.rectDest.x, self.rectDest.y = self.pos.x, self.pos.y


    def draw(self):
        # draw the player
        draw_texture_pro(self.texture, self.rectSrc, self.rectDest, self.origin, self.rotation, WHITE)
