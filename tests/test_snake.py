####### CODE IA #######
# Ce fichier de tests a été entièrement généré par une IA (Claude).
# Lancement depuis la racine du projet :
#     python -m unittest discover -s tests -v

import os
import sys
import unittest
from unittest.mock import patch

# Pas de fenêtre réelle pendant les tests.
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

# Racine du projet dans le path, et dossier courant = racine (les polices
# sont chargées avec un chemin relatif dans Game).
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

import pygame  # noqa: E402

from entities.Food import Food  # noqa: E402
from entities.Game import Game  # noqa: E402
from entities.Snake import Snake  # noqa: E402
from settings import GRID_HEIGHT, GRID_WIDTH  # noqa: E402

FAR_AWAY = (0, 0)  # case où l'on range la nourriture pour qu'elle ne gêne pas


def make_game(x=10, y=10):
    """Crée un jeu avec un serpent en (x, y) et la nourriture loin de lui."""
    game = Game()
    game.snake = Snake(x, y)
    game.food.x, game.food.y = FAR_AWAY
    game.entities = [game.food, game.snake]
    return game


def tick(game, n=1):
    for _ in range(n):
        game.update()


class TestMovement(unittest.TestCase):
    def tearDown(self):
        pygame.quit()

    def test_moves_one_cell_per_tick_to_the_right(self):
        game = make_game(10, 10)
        tick(game)
        self.assertEqual(game.snake.head(), (11, 10))
        tick(game)
        self.assertEqual(game.snake.head(), (12, 10))

    def test_direction_change(self):
        game = make_game(10, 10)
        game.snake.set_direction(0, 1)
        tick(game)
        self.assertEqual(game.snake.head(), (10, 11))

    def test_only_one_turn_per_tick(self):
        game = make_game(10, 10)
        game.snake.set_direction(0, -1)   # accepté
        game.snake.set_direction(-1, 0)   # ignoré : déjà un virage ce tick
        tick(game)
        self.assertEqual(game.snake.head(), (10, 9))

    def test_half_turn_refused(self):
        game = make_game(10, 10)
        tick(game, 2)                      # le serpent a plusieurs segments
        game.snake.set_direction(-1, 0)    # demi-tour
        tick(game)
        self.assertEqual(game.snake.head(), (13, 10))
        self.assertTrue(game.life)

    def test_body_returns_a_copy(self):
        game = make_game(10, 10)
        body = game.snake.body()
        self.assertIsInstance(body, tuple)
        tick(game)
        self.assertNotEqual(body, game.snake.body())


class TestFoodEaten(unittest.TestCase):
    def tearDown(self):
        pygame.quit()

    def test_score_and_length_increase_on_the_same_move(self):
        game = make_game(10, 10)
        tick(game, 2)                      # consomme la croissance initiale
        length = len(game.snake.body())
        head_x, head_y = game.snake.head()
        game.food.x, game.food.y = head_x + 1, head_y

        tick(game)

        self.assertEqual(game.score, 1)
        self.assertEqual(len(game.snake.body()), length + 1)

    def test_food_respawns_outside_the_body(self):
        game = make_game(10, 10)
        for _ in range(15):
            head_x, head_y = game.snake.head()
            game.food.x, game.food.y = head_x + 1, head_y
            tick(game)
            self.assertNotIn(game.food.pos(), game.snake.body())
        self.assertEqual(game.score, 15)


class TestCollisions(unittest.TestCase):
    def tearDown(self):
        pygame.quit()

    def test_wall_collision(self):
        game = make_game(GRID_WIDTH - 1, 5)
        body_before = game.snake.body()
        tick(game)
        self.assertFalse(game.life)
        self.assertEqual(game.snake.body(), body_before)  # corps resté valide

    def test_body_collision(self):
        game = make_game(10, 10)
        game.snake.grow(2)
        tick(game, 4)                      # longueur 5, tête en (14, 10)
        for dx, dy in [(0, 1), (-1, 0), (0, -1)]:
            game.snake.set_direction(dx, dy)
            tick(game)
        self.assertFalse(game.life)

    def test_head_can_take_the_freed_tail_cell(self):
        game = make_game(10, 10)
        game.snake.grow(1)
        tick(game, 3)                      # longueur 4
        for dx, dy in [(0, 1), (-1, 0), (0, -1)]:
            game.snake.set_direction(dx, dy)
            tick(game)
        self.assertTrue(game.life)
        self.assertEqual(game.snake.head(), (12, 10))


class TestFood(unittest.TestCase):
    def test_respawn_on_the_only_free_cell(self):
        occupied = {(x, y) for x in range(GRID_WIDTH) for y in range(GRID_HEIGHT)}
        occupied.discard((7, 3))
        food = Food()
        for _ in range(10):
            self.assertTrue(food.respawn(occupied))
            self.assertEqual(food.pos(), (7, 3))

    def test_full_grid_returns_false_without_infinite_loop(self):
        occupied = {(x, y) for x in range(GRID_WIDTH) for y in range(GRID_HEIGHT)}
        food = Food()
        self.assertFalse(food.respawn(occupied))
        self.assertIsNone(food.pos())


class TestGameStates(unittest.TestCase):
    def tearDown(self):
        pygame.quit()

    def test_state_is_stable_after_game_over(self):
        game = make_game(GRID_WIDTH - 1, 5)
        tick(game)
        self.assertFalse(game.life)
        body, score, food = game.snake.body(), game.score, game.food.pos()
        tick(game, 10)
        self.assertEqual(game.snake.body(), body)
        self.assertEqual(game.score, score)
        self.assertEqual(game.food.pos(), food)

    def test_victory_when_no_free_cell_is_left(self):
        game = make_game(10, 10)
        game.food.x, game.food.y = 11, 10
        with patch.object(game.food, "respawn", return_value=False):
            tick(game)
        self.assertTrue(game.victory)
        self.assertFalse(game.is_playing())

    def test_quit_event_stops_the_game(self):
        game = make_game()
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        game.handle_events()
        self.assertFalse(game.running)

    def test_escape_stops_the_game(self):
        game = make_game()
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE))
        game.handle_events()
        self.assertFalse(game.running)

    def test_restart_with_y_after_game_over(self):
        game = make_game(GRID_WIDTH - 1, 5)
        tick(game)
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_y))
        game.handle_events()
        self.assertTrue(game.is_playing())
        self.assertEqual(game.score, 0)


if __name__ == "__main__":
    unittest.main()

