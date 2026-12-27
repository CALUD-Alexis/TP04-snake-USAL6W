"""Point d'entrée du jeu Snake : crée une partie et la lance."""
from entities.Game import Game
# from entities.MovingEntity import MovingEntity
# MovingEntity.set_cell_size(20)

if __name__ == '__main__':
    game = Game()
    game.run()