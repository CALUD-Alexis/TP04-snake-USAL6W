import pygame

CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
screen = pygame.display.set_mode((GRID_WIDTH * CELL_SIZE, GRID_HEIGHT * CELL_SIZE))

class Entity:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def update(self, game):
        pass

    def draw(self, screen):
        cell = pygame.Rect(self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, (255, 0, 0), cell)

class MovingEntity(Entity):
    DEFAULT_SPEED = 10
    
    def __init__(self, x, y):
        super().__init__(x, y)
        self._dx = 1
        self._dy = 0

    def update(self, game):
        self.x += self._dx
        self.y += self._dy
    

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True


test = MovingEntity(0, 0)
test.update(screen)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    test.draw(screen)  

    pygame.display.flip()
    clock.tick(MovingEntity.DEFAULT_SPEED)

pygame.quit()