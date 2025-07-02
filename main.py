#this allows us to use code from
#the open-source pygame library
#throughout this file
import pygame

from constants import *



def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while(True):
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    # print("Starting Asteroids!")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")
    # print(f"ASTEROID_MIN_RADIUS: {ASTEROID_MIN_RADIUS} ")
    # print(f"ASTEROID_KINDS: {ASTEROID_KINDS}")
    # print(f"ASTEROID_SPAWN_RATE: {ASTEROID_SPAWN_RATE}")
    # print(f"ASTEROID_MAX_RADIUS: {ASTEROID_MAX_RADIUS}")



if __name__ == "__main__":
    main()
