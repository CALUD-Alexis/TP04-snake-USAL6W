import pygame
from random import randint

CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
screen = pygame.display.set_mode((GRID_WIDTH * CELL_SIZE, GRID_HEIGHT * CELL_SIZE))

def random_position():
    return randint(0, GRID_WIDTH - 1), randint(0, GRID_HEIGHT - 1)

class Entity:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color

    def draw(self, screen):
        cell = pygame.Rect(self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, self.color, cell)


class MovingEntity(Entity):
    DEFAULT_SPEED = 10
    
    def __init__(self, x, y, color):
        super().__init__(x, y, color)
        self._dx = 1
        self._dy = 0
        self.color = color
    

class Snake(MovingEntity):
    def __init__(self, x, y, color):
        super().__init__(x, y, color)
        self._body = [(x, y)]
        self._grow_pending = 2
        self.life = True


    def head(self):
        return self._body[0]
    

    def body(self):
        return (self._body)

    
    def grow(self, n=1):
        self._grow_pending += n

    
    def set_direction(self, dx, dy):
        if self._dx != dx and self._dy != dy:
            self._dx = dx
            self._dy = dy

    def update(self, game):
        x, y = self._body[0]
        new_x, new_y = x + self._dx, y + self._dy

        if (new_x, new_y) in self._body or new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            self.life = False
            return
        
        self._body.insert(0, (new_x, new_y))
        if self._grow_pending == 0:
            self._body.pop()
        else:
            self._grow_pending -= 1
    
    def draw(self, screen):
        for x, y in self._body:
            cell = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, self.color, cell)

class Food(Entity):
    def __init__(self):
        x, y = random_position()
        super().__init__(x, y, (255, 0, 0))

    def position(self):
        return (self.x, self.y)
    
    def eaten(self, body):
        self.x, self.y = random_position()
        while self.position() in body:
            self.x, self.y = random_position()


pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True


snake = Snake(10, 10, (0, 255, 0))
food = Food()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                snake.set_direction(0, -1)
            elif event.key == pygame.K_q:
                snake.set_direction(-1, 0)
            elif event.key == pygame.K_s:
                snake.set_direction(0, 1)
            elif event.key == pygame.K_d:
                snake.set_direction(1, 0)
        

    
    snake.update(screen)

    if snake.head() == food.position():
        snake.grow()
        food.eaten(snake.body())
    
    screen.fill((0, 0, 0))
    food.draw(screen)  
    snake.draw(screen)  

    pygame.display.flip()
    clock.tick(MovingEntity.DEFAULT_SPEED)

    if not snake.life:
        running = False

pygame.quit()