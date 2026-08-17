import sys
from turtle import update
import pygame
import asteroidfield
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_SHOOT_SPEED
from logger import log_state, log_event
from player import *
from asteroid import *
from asteroidfield import AsteroidField
from shot import Shot
from scoreboard import Scoreboard
from buffboard import Buffboard

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # INITIALIZE GAME

    pygame.init()

    # GROUPS

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroidfield = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    Scoreboard.containers = (drawable,)
    Buffboard.containers = (drawable,)

    # OBJECTS

    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2 )
    field = AsteroidField()
    s_board = Scoreboard()
    b_board = Buffboard()

    # VARIABLES

    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # MAIN GAME LOOP

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        for i in drawable:
            i.draw(screen)
        updatable.update(dt)
        player.shot_gap -= dt
        for i in asteroids:
            if player.collision_with(i):
                log_event("player_hit")
                print("Game over!")
                print(f"Your Score was {s_board.score}!")
                sys.exit()
            for shot in shots:
                if shot.collision_with(i):
                    log_event("asteroid_shot")
                    shot.kill(), i.split()
                    s_board.tick_score()
                    if s_board.score % 50 == 0:
                        player.buff_shot()

        pygame.display.flip()

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
