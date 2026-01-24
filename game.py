from os.path import join
from settings import *
from player import Player
from enemy import Enemy
from animations import Animation
from explosion import Explosion

#Gameplay
class Game:
    def __init__(self):
        
        self.menu_music = load_music_stream(join("assets", "music", "FutureAmbient_4.wav"))
        self.meun_bg_img = load_texture(join("assets", "shotgun", "idle", "survivor-idle_shotgun_0.png"))
        self.state = 'menu' 


    def initialize_game_objects(self):
        # random background from assets
        self.bg_load()

        #game sounds and music
        self.explosion_sound = load_sound(join("assets", "sound", "Explosion.wav"))
        self.laser_sound = load_sound(join("assets", "sound", "Laser_Shoot.wav"))

       
        self.game_over_music = load_music_stream(join("assets", "music", "HipHopNoir_1.wav"))
        
        selcted_game_music = random.choice(["8Bit_2.wav", "8Bit_3.wav", "DarkDnB_3.wav"])
        self.game_music = load_music_stream(join("assets", "music", f"{selcted_game_music}"))

        
        #animation
        self.anim = Animation()
        self.anim.load_texture_assets()
        
        #player
        self.player_texture = load_texture(join("assets", "shotgun", "idle", "survivor-idle_shotgun_0.png"))
        self.player = Player(self.anim.player_anim)
        self.enemy_killed = 0

        #player attack laser
        self.laser_texture = load_texture(join("assets", "laser", "laserGreen.png"))
        self.lasers = []

        #enemy
        self.enemies = []

        #explosion
        self.explosions = []

        #game system
        self.current_level = 0
        self.timer = ENEMY_WAVE_TIMER
        self.current_time = get_time()
        self.is_all_enemies_dead = True
        self.timer_running = True


    def bg_load(self):
        random_background = random.randint(1, 3)
        self.background = load_texture(join("assets", "background", f"backgrounddetailed{random_background}.png"))

    #game state: menu
    def menu_update(self):
        if not is_music_stream_playing(self.menu_music):
            play_music_stream(self.menu_music)
        update_music_stream(self.menu_music)

        if is_key_pressed(KEY_ENTER):
            self.initialize_game_objects()
            stop_music_stream(self.menu_music)
            self.state = 'game_start'

        # # UI test (go to game over)
        # if is_key_pressed(KEY_G):
        #     self.initialize_game_objects()
        #     self.state = 'game_over'

    #game state: game over
    def game_over_update(self):
        if not is_music_stream_playing(self.game_over_music):
            play_music_stream(self.game_over_music)
        update_music_stream(self.game_over_music)

        if is_key_pressed(KEY_LEFT_CONTROL):
            stop_music_stream(self.game_over_music)
            self.state = 'menu'

        if is_key_pressed(KEY_R):
            #restart the game
            self.initialize_game_objects()
            stop_music_stream(self.game_over_music)
            self.state = 'game_start'
        
    #game state: game start
    def game_update(self, dt):
        if not is_music_stream_playing(self.game_music):
            play_music_stream(self.game_music)
        update_music_stream(self.game_music)
        # go to menu
        if is_key_pressed(KEY_LEFT_CONTROL):
            stop_music_stream(self.game_music)
            self.state = 'menu'

        # game running
        if not self.player.is_dead:
            #player update
            self.player.move(dt)

            #laser update
            if (is_key_pressed(KEY_SPACE)):
                self.lasers.append(self.player.shoot())
                play_sound(self.laser_sound)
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
                
                #collisions
                self.check_collisions(enemy)

            # run explo anim and delete it after it's over
            for explosion in self.explosions:
                explosion.animation(dt)
                if explosion.is_over:
                    stop_sound(self.explosion_sound)
                    self.explosions.remove(explosion)

            
            # after all updates
            self.is_all_dead()
            self.wave_system()
        else:
            stop_music_stream(self.game_music)
            self.state = 'game_over'

    #Game logic
    def run(self, dt):
        # all states
        if self.state == 'menu':
            self.menu_update()

        if self.state == 'game_start':
            self.game_update(dt)

        if self.state == 'game_over':
            self.game_over_update()

    #wave system and countdown
    def wave_system(self):
        if self.is_all_enemies_dead :
            if self.timer_running:
                self.current_time = get_time() # get the time to start the timer (only once)
                
                #player can only heal himself between waves
                self.player.can_heal = True 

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
                    #healing when all enemies died and timer is counting
                    if self.player.can_heal:
                        if is_key_pressed(KEY_H):
                            self.player.heal(PLAYER_HEALING_POINT)
                            self.player.can_heal = False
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

    # spawn enemies based on the level
    def create_enemies(self):
        self.player.can_heal = False
        for i in range(int(self.current_level) * ENEMIES_PER_WAVE):
            spawn_position = self.get_spawn_position()
            enemy_instance = Enemy(self.anim.enemy_anim, spawn_position)
            self.enemies.append(enemy_instance) 

        else:
            pass      


    def is_all_dead(self):
        # check if they're all dead
        if (len(self.enemies)) <= 0:
            self.is_all_enemies_dead = True
        else:
            self.is_all_enemies_dead = False

    #game collisions
    def check_collisions(self, enemy):

        #collision between anemy and player
        if check_collision_recs(Rectangle(self.player.pos.x - self.player_texture.width // 6, self.player.pos.y - self.player_texture.height // 6, self.player_texture.width / 5, self.player_texture.height / 5),
                                            Rectangle(int(enemy.rectDest.x) - int(enemy.rectDest.width/2), int(enemy.rectDest.y) - int(enemy.rectDest.height/2), 
                                                        int(enemy.rectDest.width/1.5), int(enemy.rectDest.height/1.5))):
            self.player.get_damage(enemy.inflict_damage())
            if enemy in self.enemies:
                # create explosion
                self.explosions.append(Explosion(self.anim.explosion_anim, Vector2(enemy.rectDest.x + enemy.dir.x * 2, 
                                                                                   enemy.rectDest.y + enemy.dir.y * 2)))
                self.enemies.remove(enemy)
                play_sound(self.explosion_sound)
            

            # collision between enemy and laser
        for laser in self.lasers:
            if check_collision_recs(Rectangle(laser.pos.x - self.laser_texture.width // 2, laser.pos.y - self.laser_texture.height // 2, self.laser_texture.width, self.laser_texture.height),
                                            Rectangle(int(enemy.rectDest.x) - int(enemy.rectDest.width/3), int(enemy.rectDest.y) - int(enemy.rectDest.height/3), 
                                                        int(enemy.rectDest.width/1.7), int(enemy.rectDest.height/1.7))):
                if enemy in self.enemies:
                    #create explosion
                    self.explosions.append(Explosion(self.anim.explosion_anim, 
                                                     Vector2(enemy.rectDest.x + enemy.dir.x * 2, 
                                                                enemy.rectDest.y + enemy.dir.y * 2)))
                    self.enemies.remove(enemy)
                    play_sound(self.explosion_sound)
                    self.enemy_killed += 1
                self.lasers.remove(laser)

    #draw men info
    def menu_info(self):
        draw_text('Press ESC to exit', 750, 420, 15, COMMAND_COLOR)
        draw_text('return to Menu: LEFT CTRL', 10, 420, 15, COMMAND_COLOR)

    # Game renderer
    def draw(self):

        if self.state == 'menu':
            #menu background
            draw_rectangle(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT, MENU_BG_COLOR)
            draw_texture_ex(self.meun_bg_img, Vector2(870, 320), 180, 1, WHITE)
            draw_texture_ex(self.meun_bg_img, Vector2(0, 30), 0, 1, WHITE)

            # menu text
            draw_text(f"Bob the Survivor", 200, 50, 60, (RED))
            draw_text(f"Commands:", 310, 150, 50, GREEN)
            draw_text(f"up/down: Move forward/backward", 210, 200, 25, COMMAND_COLOR)
            draw_text('left/right : Rotation', 300, 230, 25, COMMAND_COLOR)
            draw_text('Space : Shoot', 340, 260, 25, ORANGE)
            draw_text('Press ENTER to start', 50, 320, 70, START_COLOR)
            self.menu_info()

        # the game is over(player is dead)
        if self.state == 'game_over':

            #background
            draw_texture(self.background, 0, 0, WHITE)
            draw_texture(self.background, self.background.width, 0, WHITE)
           
            draw_text(f"You DIED !", 200, 80, 100, RED)
            draw_text(f"Level reached: {self.current_level}", 250, 200, 50, COMMAND_COLOR)
            draw_text(f"Enenmies defeated: {self.enemy_killed}", 300, 250, 30, YELLOW)
            draw_text('press R to restart', 50, 320, 80, START_COLOR)
            self.menu_info()

        # the game starts
        if self.state == 'game_start':
            
            #background
            draw_texture(self.background, 0, 0, WHITE)
            draw_texture(self.background, self.background.width, 0, WHITE)

            #explosion
            for explosion in self.explosions:
                explosion.draw()

            #player
            self.player.draw()

            #enemy
            for enemy in self.enemies:
                enemy.draw()

            #laser
            for laser in self.lasers:
                laser.draw(self.laser_texture)

            #countdown
            if get_time() - self.current_time <= self.timer:
                draw_text(f"Get Ready: {int(self.timer - (get_time() - self.current_time))}", 300, 200, 50, COMMAND_COLOR)
                # press H to heal
                if self.player.can_heal and self.player.health <= PLAYER_MAX_HEALTH_FOR_HEALING:
                    draw_text(f'Press H: get {PLAYER_HEALING_POINT}% life point', 250, 270,  35, ORANGE)
            #game info
            draw_text(f'Level: {self.current_level}', 50, 15, 25, SKYBLUE)
            draw_text(f'Enemies Remaining: {len(self.enemies)}', 50, 45, 25, RED)


            #menu/exit info
            self.menu_info()

            
            #player health color
            health_color = GREEN
            if  20 < self.player.health <= 50:
                health_color = YELLOW
            elif self.player.health <= 20:
                health_color = RED
            
            #health info
            draw_text(f'Health: ', 600, 12, 25, GREEN)
            draw_text(f'{self.player.health}%', 730, 40, 25, health_color)
            draw_rectangle(698, 18, 105, 15, (45, 0, 0, 225))
            draw_rectangle(700, 20, self.player.health, 10, health_color)
       


