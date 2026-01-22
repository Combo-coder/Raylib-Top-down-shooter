from settings import *

class Explosion:
    def __init__(self, anim_textures, pos):
        #anim data
        self.frame_time = 0 
        self.img_duration = 0.1
        self.img_index = 0

        self.is_over = False

        self.anim_textures = anim_textures
        self.texture = anim_textures[self.img_index]

        self.pos = pos
        self.rectSrc = Rectangle(0, 0, self.texture.width, self.texture.height)
        # Rect where to place the texture from srcRect(width and height to resize the original texture)
        self.rectDest = Rectangle(self.pos.x, self.pos.y, self.texture.width/1.5, self.texture.height/1.5)
        self.origin = Vector2( self.texture.width / 3, self.texture.height / 3)

   
    def animation(self, dt):
        """
        Docstring for anim
        
        each frame (img_index) has a duration (img_duration) before moving to the next img/frame
        frame_time checks if this current frame( img_index ) has exceeded the frame duration
        """
        # each texture(frame) duration
        self.frame_time += dt
        if self.frame_time >= self.img_duration:
            self.img_index += 1
            self.frame_time = 0

            # at the end of animation
            if self.img_index >= len(self.anim_textures):
                self.is_over = True
            else:
                pass
            
        #update texture before drawing
        self.texture = self.anim_textures[self.img_index % len(self.anim_textures)]

    
    def draw(self):
        draw_texture_pro(self.texture, self.rectSrc, self.rectDest, self.origin, 0, WHITE)