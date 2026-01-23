from settings import *
from game import Game

# initialize opengl window
init_window(WINDOW_WIDTH, WINDOW_HEIGHT, "BOB THE SURVIVOR")
init_audio_device()

# Game instance
game = Game()


while not window_should_close():

    # game update part
    deltatime = get_frame_time()
    game.run(deltatime)

    # game drawing part
    begin_drawing()
    clear_background(BLACK)
    game.draw()
    end_drawing()

#unload ressources
close_audio_device()
close_window()