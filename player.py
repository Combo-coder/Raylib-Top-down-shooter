from settings import *
from laser import Laser

class Player:
    def __init__(self, animations):
        # load player data
        self.pos = Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2) # center of screen
        self.health = 100
        self.is_dead = False
        self.state = 'idle'
        # allow player to heal himself
        self.can_heal = False

        #anim data
        self.frame_time = 0
        self.img_duration = 0.005
        self.img_index = 0

        #get all animations (dict)
        self.anim_textures = animations

        #get the textures(anim) based on current player state (idle/move)
        self.current_anim = self.anim_textures.get(self.state) 
        self.texture = self.current_anim[0]


        # part of the texture to draw(entire texture here)
        self.rectSrc = Rectangle(0, 0, self.texture.width, self.texture.height)

        # Rect where to place the texture from srcRect(width and height to resize the original texture)
        self.rectDest = Rectangle(self.pos.x, self.pos.y, self.texture.width/3, self.texture.height/3)

        self.origin = Vector2( self.texture.width / 6, self.texture.height / 6 + PLAYER_WEAPON_OFFSET_Y) #origin center
        self.dir = Vector2(1, 0)
        self.rotation = 0


    #check the player is going off screen
    def border_collide(self,):
        #vertical collision
        if self.pos.x <= WINDOW_BORDER_TOP:
            self.pos.x = WINDOW_BORDER_TOP
        elif self.pos.x >= WINDOW_WIDTH - self.rectDest.width / 3 - WINDOW_BORDER_BOTTOM:
            self.pos.x = WINDOW_WIDTH - self.rectDest.width / 3 -WINDOW_BORDER_BOTTOM

        #horizontal collision
        if self.pos.y <= WINDOW_BORDER_TOP:
            self.pos.y = WINDOW_BORDER_TOP
        elif self.pos.y >= WINDOW_HEIGHT - self.rectDest.height / 3 - WINDOW_BORDER_BOTTOM:
            self.pos.y = WINDOW_HEIGHT - self.rectDest.height / 3 - WINDOW_BORDER_BOTTOM

    # player motion
    def move(self, dt):
        #moving forward
        if is_key_down(KEY_UP):
            self.pos.x += self.dir.x * PLAYER_SPEED * dt
            self.pos.y += self.dir.y * PLAYER_SPEED * dt
            self.state = 'move'

        #moving backward
        elif is_key_down(KEY_DOWN):
            self.pos.x -= self.dir.x * PLAYER_SPEED * dt
            self.pos.y -= self.dir.y * PLAYER_SPEED * dt
            self.state = 'move'

        else:
            self.state = 'idle'

        self.current_anim = self.anim_textures.get(self.state)
        self.run_anim(dt)
        self.border_collide()
    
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

    #get the player pos for enemies
    def get_position(self):
        return self.pos

    #healing function
    def heal(self, life_point):
        # player can only heal if life <= PLAYER_MAX_HEALTH_FOR_HEALING
        if self.health <= PLAYER_MAX_HEALTH_FOR_HEALING:
            self.health += life_point
        else:
            self.can_heal = False

    # get damage from enemies
    def get_damage(self, damage):
        if self.health - damage <= 0:
            self.health = 0
            self.is_dead = True
        else:
            self.health -= damage
            self.is_dead = False

        return self.health

    def shoot(self):
        offset = self.texture.width/6
        laser_position = Vector2(self.pos.x + self.dir.x * offset, 
            (self.pos.y + self.dir.y * offset))
        laser = Laser(laser_position, self.dir, self.rotation)
        return laser


    def run_anim(self, dt):
        """
            each frame (img_index) has a duration (img_duration) before moving to the next img/frame
                frame_time checks if this current frame( img_index ) has exceeded the frame duration
        """
        # each texture(frame) duration
        self.frame_time += dt
        if self.frame_time >= self.img_duration:
            self.img_index += 1
            self.frame_time = 0

        #update texture before drawing
        self.texture = self.current_anim[self.img_index % len(self.current_anim)]

    def draw(self):
        # collision box
        #draw_rectangle(int(self.pos.x) - self.texture.width // 6, int(self.pos.y) - self.texture.height // 6, self.texture.width // 5, self.texture.height//5, ORANGE)
        
        #draw_texteure_pro allow us to resize a sprite and define origin for rotation
        draw_texture_pro(self.texture, self.rectSrc, self.rectDest, self.origin, self.rotation, WHITE)
        
