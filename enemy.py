from settings import *


class Enemy:
    def __init__(self, texture, pos):

        self.texture = texture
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

        # define rotation from the player movement
        self.rotation = enemy_rotation_to_player(self.dir)
        # moving toward target
        self.pos.x += self.dir.x * ENEMY_SPEED * dt
        self.pos.y += self.dir.y * ENEMY_SPEED * dt 
        #update rectDest before drawing
        self.rectDest.x, self.rectDest.y = self.pos.x, self.pos.y

    def on_collision_enter(self, other_enemies):
       # check if current character is colliding with others
        for other_enemy in other_enemies:
            if other_enemy is not self:
                # perfect pixel collider
                if check_collision_recs(Rectangle(int(self.rectDest.x) - int(self.rectDest.width/2), int(self.rectDest.y) - int(self.rectDest.height/2), 
                                                        int(self.rectDest.width/1.4), int(self.rectDest.height/1.4)),
                                                   Rectangle(int(other_enemy.rectDest.x) - int(other_enemy.rectDest.width/2), int(other_enemy.rectDest.y) - int(other_enemy.rectDest.height/2), 
                                                             int(other_enemy.rectDest.width/1.5), int(other_enemy.rectDest.height/1.5))):
                    
                    dist_between = Vector2(other_enemy.pos.x - self.pos.x, 
                                                other_enemy.pos.y - self.pos.y)
                    
                    dist_between = vector2_normalize(dist_between)
                    # make current character go backward using "-self.dir_between_them" (back them up)
                  
                    self.pos.x -= dist_between.x * MIN_DISTANCE 
                    self.pos.y -= dist_between.y * MIN_DISTANCE

                    self.rectDest.x, self.rectDest.y = self.pos.x, self.pos.y


    # destroy himself after colliding with player or laser
    def destroy(self):
        print("destroyed")

    #draw enemy texture
    def draw(self):
        # draw_rectangle(int(self.rectDest.x) - int(self.rectDest.width/3), int(self.rectDest.y) - int(self.rectDest.height/3), 
                            #   int(self.rectDest.width/1.7), int(self.rectDest.height/1.7), YELLOW)
        draw_texture_pro(self.texture, self.rectSrc, self.rectDest, self.origin, self.rotation, WHITE)