from settings import *


class Enemy:
    def __init__(self, anim_textures, pos):

        #anim data
        self.frame_time = 0
        self.img_duration = 0.05
        self.img_index = 0

        #get all textures for animation 
        self.anim_textures = anim_textures
        self.texture = anim_textures[self.img_index]

        self.pos = pos
        self.dir = Vector2(0, 0)
        self.rotation = 0
        self.rectSrc = Rectangle(0, 0, self.texture.width, self.texture.height)
        # Rect where to place the texture from srcRect(width and height to resize the original texture)
        self.rectDest = Rectangle(self.pos.x, self.pos.y, self.texture.width/3, self.texture.height/3)
        self.origin = Vector2( self.texture.width / 6, self.texture.height / 6)



    def move_to(self, target, dt):
        #distance(direction) between target and this character
        self.dir = Vector2(target.x - self.pos.x, 
                                target.y - self.pos.y)
        if vector2_distance(target, self.pos) > DISTANCE_FROM_PLAYER:
            self.dir = vector2_normalize(self.dir)
        else:
            self.dir.x = 0
            self.dir.y = 0

        # define rotation based on the player movement
        self.rotation = enemy_rotation_to_player(self.dir)

        # moving toward target
        self.pos.x += self.dir.x * ENEMY_SPEED * dt
        self.pos.y += self.dir.y * ENEMY_SPEED * dt 

        #run moving animation
        self.anim(dt)

        #update rectDest before drawing
        self.rectDest.x, self.rectDest.y = self.pos.x, self.pos.y

    def on_collision_enter(self, other_enemies):
       # check if current character is colliding with others
        for other_enemy in other_enemies:
            if other_enemy is not self:
                # perfect pixel collider (based on texture size)
                if check_collision_recs(Rectangle(int(self.rectDest.x) - int(self.rectDest.width/2), int(self.rectDest.y) - int(self.rectDest.height/2), 
                                                        int(self.rectDest.width/1.4), int(self.rectDest.height/1.4)),
                                                   Rectangle(int(other_enemy.rectDest.x) - int(other_enemy.rectDest.width/2), int(other_enemy.rectDest.y) - int(other_enemy.rectDest.height/2), 
                                                             int(other_enemy.rectDest.width/1.5), int(other_enemy.rectDest.height/1.5))):
                    
                    dist_between = Vector2(other_enemy.pos.x - self.pos.x, 
                                                other_enemy.pos.y - self.pos.y)
                    
                    dist_between = vector2_normalize(dist_between)

                    # make current character go backward a little bit after the collision
                    self.pos.x -= dist_between.x * MIN_DISTANCE 
                    self.pos.y -= dist_between.y * MIN_DISTANCE

                    #update positions
                    self.rectDest.x, self.rectDest.y = self.pos.x, self.pos.y


    # destroy himself after colliding with player or laser
    def inflict_damage(self):
        return ENEMY_DAMAGE

    # animation
    def anim(self, dt):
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
        self.texture = self.anim_textures[self.img_index % len(self.anim_textures)]


    #draw enemy texture
    def draw(self):
       draw_texture_pro(self.texture, self.rectSrc, self.rectDest, self.origin, self.rotation, WHITE)