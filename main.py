import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():

    pygame.init()

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots     = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers =   (asteroids, updatable, drawable)
    Shot.containers =   (shots, updatable, drawable)
    AsteroidField.containers =  (updatable,)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        updatable.update(dt)

        for rock in list(asteroids):
            if player.collides_with(rock):
                print("Game over!")
                pygame.quit()
                sys.exit(0)

        for rock in list(asteroids):
            for bullet in list(shots):
                if bullet.collides_with(rock):
                    bullet.kill()
                    rock.split()
                    break

        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)

        pygame.display.flip() #Refresh screen

        dt = clock.tick(60) / 1000 # convert ms -> s

if __name__ == "__main__":
    main()
