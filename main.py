import pygame
from entities.Entity import Entity

running = True
WIDTH = 600
HEIGHT = 400

entity = Entity(WIDTH, HEIGHT)


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    entity.clock.tick(60)


pygame.quit()