from os.path import join
from settings import *
from player import Player
from enemy import Enemy

#Gameplay
class Game:
    def __init__(self):
        # background
        self.background = load_texture(join("assets", "background", "backgrounddetailed1.png"))
        
        #player
        self.player_texture = load_texture(join("assets", "shotgun", "idle", "survivor-idle_shotgun_0.png"))
        self.player = Player(self.player_texture)

        #player attack laser
        self.laser_texture = load_texture(join("assets", "laser", "laserGreen.png"))
        self.lasers = []

        #enemy
        self.enemy_texture = load_texture((join("assets", "tds_zombie", "move", "skeleton-move_0.png")))
        self.enemies = []

        #game system
        self.current_level = 0
        self.timer = ENEMY_WAVE_TIMER
        self.current_time = get_time()
        self.is_all_enemies_dead = True
        self.timer_running = True
        


    #Game logic
    def run(self, dt):
        #player update
        self.player.move(dt)

        #laser update
        if (is_key_pressed(KEY_SPACE)):
            self.lasers.append(self.player.shoot())
        for laser in self.lasers:
            laser.move(dt)
            # check if laser is off screen + max range after
            if (laser.pos.x < -LASER_MAX_RANGE or 
                laser.pos.x > WINDOW_WIDTH + LASER_MAX_RANGE or 
                laser.pos.y < -LASER_MAX_RANGE or 
                laser.pos.y > WINDOW_HEIGHT + LASER_MAX_RANGE ):
                self.lasers.remove(laser)

        #enemy update
        for enemy in self.enemies:
            enemy.move_to(self.player.get_position(), dt)
            enemy.on_collision_enter(self.enemies)
            
            #collision between anemy and player
            if check_collision_recs(Rectangle(self.player.pos.x - self.player_texture.width // 6, self.player.pos.y - self.player_texture.height // 6, self.player_texture.width / 5, self.player_texture.height / 5),
                                            Rectangle(int(enemy.rectDest.x) - int(enemy.rectDest.width/2), int(enemy.rectDest.y) - int(enemy.rectDest.height/2), 
                                                        int(enemy.rectDest.width/1.5), int(enemy.rectDest.height/1.5))):
                enemy.destroy()

            # collision between enemy and laser
            for laser in self.lasers:
                if check_collision_recs(Rectangle(laser.pos.x - self.laser_texture.width // 2, laser.pos.y - self.laser_texture.height // 2, self.laser_texture.width, self.laser_texture.height),
                                            Rectangle(int(enemy.rectDest.x) - int(enemy.rectDest.width/3), int(enemy.rectDest.y) - int(enemy.rectDest.height/3), 
                                                        int(enemy.rectDest.width/1.7), int(enemy.rectDest.height/1.7))):
                    self.enemies.remove(enemy)
                    self.lasers.remove(laser)

        # check if they're all dead
        if (len(self.enemies)) <= 0:
            self.is_all_enemies_dead = True
        else:
            self.is_all_enemies_dead = False
        

        self.wave_system()
        
    #wave system and countdown
    def wave_system(self):
        if self.is_all_enemies_dead :
            if self.timer_running:
                self.current_time = get_time() # get the time to start the timer (only once)
                self.timer_running = False # desable timer
                
            else:
                # After the end of timer
                if self.spawn_timer() >= self.timer:
                    # next level / next wave
                    if self.current_level + 1 > MAX_LEVEL:
                        self.current_level = MAX_LEVEL
                    else:
                        self.current_level += 1

                    self.create_enemies()
                    self.is_all_enemies_dead = False
                    # activate timer to wait for enemy list to be empty and get the current_time (only once)
                    self.timer_running = True 
                else:
                    pass

    # wave timer
    def spawn_timer(self):
       return get_time() - self.current_time
    
    # enemies should appear off screen
    def get_spawn_position(self):
        # which side is he going to spawn ?
        side = random.choice(['left', 'right', 'top', 'bottom'])

        # for each side, what is his options ?
        if side == 'left':
            x = random.randint(-SPAWN_MARGIN, 0)
            y = random.randint(0, WINDOW_HEIGHT)
        if side == 'right':
            x = random.randint(WINDOW_WIDTH, WINDOW_WIDTH + SPAWN_MARGIN)
            y = random.randint(0, WINDOW_HEIGHT)
        if side == 'top':
            x = random.randint(0, WINDOW_WIDTH)
            y = random.randint(-SPAWN_MARGIN, 0)
        if side == 'bottom':
            x = random.randint(0, WINDOW_WIDTH)
            y = random.randint(WINDOW_HEIGHT, WINDOW_HEIGHT + SPAWN_MARGIN)

        return Vector2(x, y)

    def create_enemies(self):
        for i in range(int(self.current_level) * ENEMIES_PER_WAVE):
            spawn_position = self.get_spawn_position()
            enemy_instance = Enemy(self.enemy_texture, spawn_position)
            self.enemies.append(enemy_instance) 

        else:
            pass      

    # Game renderer
    def draw(self):
        #background
        draw_texture(self.background, 0, 0, WHITE)
        draw_texture(self.background, self.background.width, 0, WHITE)

        self.player.draw()

        #enemy
        for enemy in self.enemies:
            enemy.draw()

        #laser
        for laser in self.lasers:
            laser.draw(self.laser_texture)

        #countdown
        if get_time() - self.current_time <= self.timer:
            draw_text(f"Get Ready: {int(self.timer - (get_time() - self.current_time))}", 250, 250, 50, WHITE)

        #game info
        draw_text(f'Level: {self.current_level}', 50, 50, 25, SKYBLUE)
        draw_text(f'Enemies Remaining: {len(self.enemies)}', 50, 80, 25, SKYBLUE)
