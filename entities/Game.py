import pygame
from settings import GRID_HEIGHT, GRID_WIDTH
from entities.MovingEntity import MovingEntity
from entities.Food import Food
from entities.Snake import Snake


class Game:
    def __init__(self) -> None:
        pygame.init()

        self.__width = MovingEntity.CELL_SIZE * GRID_WIDTH
        self.__height = MovingEntity.CELL_SIZE * GRID_HEIGHT
        self.__screen = pygame.display.set_mode((self.__width , self.__height))
        
        pygame.display.set_caption('SNAKE')
        self.__clock = pygame.time.Clock()

        self.__running = True

        self.__tilte_font = pygame.font.Font('font/daydream_3/Daydream DEMO.otf', 32)
        self.__text_font = pygame.font.Font('font/consola_mono/ConsolaMono-Book.ttf', 16)

        self.__gameover_text = self.__tilte_font.render('Game Over', True, (255, 255, 255))
        self.__victory_text = self.__tilte_font.render('Victoire', True, (255, 255, 255))
        self.__text = self.__text_font.render('Appuyer sur Y pour recommencer ou N pour quitter', True, (255, 255, 255))

        self.__gameover_rect = self.__gameover_text.get_rect(center=(self.__width // 2, self.__height // 2))
        self.__victory_rect = self.__victory_text.get_rect(center=(self.__width // 2, self.__height // 2))
        self.__text_rect = self.__text.get_rect(center=(self.__width // 2 , self.__height // 2 + 40))
        
        self.__reset()
    
    def __reset(self):
        self.__score = 0
        self.__snake = Snake(GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.__food = Food()
        self.__food.respawn(self.__snake.body())
        self.__entities = [self.__food, self.__snake]
        self.__life = True
        self.__victory = False

    def score(self):
        return self.__score

    def is_alive(self):
        return self.__life

    def is_victory(self):
        return self.__victory

    def is_running(self):
        return self.__running
    
    def snake(self):
        return self.__snake
    
    def food(self):
        return self.__food
    
    def lose(self):
        self.__life = False
    
    def add_point(self):
        self.__score += 1
    
    def win(self):
        self.__victory = True
    

    def __draw(self):

        if self.is_playing():
            self.__screen.fill((0, 0, 0))
            for e in self.__entities:
                e._draw(self.__screen)
        elif self.__victory:
            self.__screen.blit(self.__victory_text, self.__victory_rect)
            self.__screen.blit(self.__text, self.__text_rect)
        else:
            self.__screen.blit(self.__gameover_text, self.__gameover_rect)
            self.__screen.blit(self.__text, self.__text_rect)
        
        score = self.__text_font.render(f"Score : {self.__score}", True, (255, 255, 255))
        self.__screen.blit(score, (10, 10))

        pygame.display.flip()


    def is_playing(self):
        return self.__life and not self.__victory


    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.__running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.__running = False
                elif self.is_playing():
                    if event.key == pygame.K_z or event.key == pygame.K_UP:
                        self.__snake.set_direction(0, -1)
                    elif event.key == pygame.K_q or event.key == pygame.K_LEFT:
                        self.__snake.set_direction(-1, 0)
                    elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        self.__snake.set_direction(0, 1)
                    elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        self.__snake.set_direction(1, 0)
                else:
                    if event.key == pygame.K_y:
                        self.__reset()
                    elif event.key == pygame.K_n:
                        self.__running = False
    
    
    def _update(self):
        if self.is_playing():
            for e in self.__entities:
                e._update(self)
    
    
    def run(self):
        while self.__running:
            self._handle_events()
            self._update()
            self.__draw()
            self.__clock.tick(MovingEntity.DEFAULT_SPEED)
        pygame.quit()
