import pygame
import sys
from logger import log_state
from logger import log_event
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroid_field = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    score = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    asteroid_field_object = AsteroidField()
    game_timer = 60.0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid_object in asteroids:
            if player.collides_with(asteroid_object):
                log_event("player_hit")
                print("Game over!")
                print(f"You played for: {round(60 - game_timer)} seconds.")
                print(f"Final Score: {score}")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid_object):
                    log_event("asteroid_shot")
                    asteroid_field_object.speed_bonus += 1
                    asteroid_field_object.spawn_bonus += 0.01
                    score += 1
                    pygame.sprite.Sprite.kill(shot)
                    asteroid_object.split()

        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

        game_timer -= dt
    
        if game_timer <= 0:
            print("Time's up!")
            print(f"Final Score: {score}")
            sys.exit()

if __name__ == "__main__":
    main()
