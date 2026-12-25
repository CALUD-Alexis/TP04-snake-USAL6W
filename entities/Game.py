import pygame
from settings import GRID_HEIGHT, GRID_WIDTH, WITDH, HEIGHT, DEFAULT_SPEED
from entities.Food import Food
from entities.Snake import Snake



class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WITDH, HEIGHT))
        pygame.display.set_caption('SNAKE')
        self.clock = pygame.time.Clock()

        self.running = True

        self.tilte_font = pygame.font.Font('font/daydream_3/Daydream DEMO.otf', 32)
        self.text_font = pygame.font.Font('font/consola_mono/ConsolaMono-Book.ttf', 16)

        self.gameover_text = self.tilte_font.render('Game Over', True, (255, 255, 255))
        self.victory_text = self.tilte_font.render('Victoire', True, (255, 255, 255))
        self.text = self.text_font.render('Appuyer sur Y pour recommencer ou N pour quitter', True, (255, 255, 255))

        self.gameover_rect = self.gameover_text.get_rect(center=(WITDH // 2, HEIGHT // 2))
        self.victory_rect = self.victory_text.get_rect(center=(WITDH // 2, HEIGHT // 2))
        self.text_rect = self.text.get_rect(center=(WITDH // 2 , HEIGHT // 2 + 40))
        
        self.reset()
    
    def reset(self):
        self.score = 0
        self.snake = Snake(GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.food = Food()
        self.food.respawn(self.snake.body())
        self.entities = [self.food, self.snake]
        self.life = True
        self.victory = False


    def draw(self):

        if self.is_playing():
            self.screen.fill((0, 0, 0))
            for e in self.entities:
                e.draw(self.screen)
        elif self.victory:
            self.screen.blit(self.victory_text, self.victory_rect)
            self.screen.blit(self.text, self.text_rect)
        else:
            self.screen.blit(self.gameover_text, self.gameover_rect)
            self.screen.blit(self.text, self.text_rect)
        
        score = self.text_font.render(f"Score : {self.score}", True, (255, 255, 255))
        self.screen.blit(score, (10, 10))

        pygame.display.flip()


    def is_playing(self):
        return self.life and not self.victory


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif self.is_playing():
                    if event.key == pygame.K_z or event.key == pygame.K_UP:
                        self.snake.set_direction(0, -1)
                    elif event.key == pygame.K_q or event.key == pygame.K_LEFT:
                        self.snake.set_direction(-1, 0)
                    elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        self.snake.set_direction(0, 1)
                    elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        self.snake.set_direction(1, 0)
                else:
                    if event.key == pygame.K_y:
                        self.reset()
                    elif event.key == pygame.K_n:
                        self.running = False
    
    
    def update(self):
        if self.is_playing():
            for e in self.entities:
                e.update(self)
    
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(DEFAULT_SPEED)
        pygame.quit()
