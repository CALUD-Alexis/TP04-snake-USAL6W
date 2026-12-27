# TP04 – Snake en Pygame

USAL6W – Programmation orientée objet – IPST-CNAM 2026-2027

## Utilisation de l'IA

- **Code du jeu** (`main.py`, `settings.py`, `entities/`) : écrit par moi, sans code généré par IA.
  Pendant tout le développement, j'ai utilisé une IA (Claude) comme support : je lui posais des
  questions (fonctionnement de Pygame, gestion des événements, collisions, organisation des classes),
  puis j'écrivais et j'adaptais le code moi-même.
- **Commentaires du code** (docstrings des classes et des fonctions dans `main.py`, `settings.py`
- **Tests** (`tests/test_snake.py`) : générés par IA. Le fichier est marqué par `####### CODE IA #######`.
- **Ce README** : rédigé avec l'aide de l'IA.

## Lancement

Prérequis : Python 3.12 (ou plus récent).

```bash
git clone <url-du-depot>
cd snake
python -m venv env
source env/bin/activate          # Windows : env\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

Le jeu doit être lancé **depuis la racine du projet**, car les polices sont chargées par un chemin relatif (`font/...`).

## Commandes

| Touche | Action |
|---|---|
| Flèches ou Z / Q / S / D | Changer de direction |
| Échap ou fermeture de la fenêtre | Quitter |
| Y (écran de fin) | Recommencer |
| N (écran de fin) | Quitter |

## Règles

- Le serpent avance automatiquement d'une case à chaque tick (10 déplacements par seconde).
- Grille de 30 × 20 cases de 20 pixels (fenêtre de 600 × 400).
- Manger la nourriture : score +1 et longueur +1 dès ce déplacement.
- Toucher un mur ou son propre corps : **GAME OVER**.
- Grille entièrement remplie : **victoire**.
- La nourriture n'apparaît jamais sur le corps du serpent.
- Le demi-tour est interdit, et un seul changement de direction est pris en compte par déplacement.
- Après un GAME OVER ou une victoire, les entités ne sont plus mises à jour.

## Architecture

```
Entity : update(game), draw(screen)
 ├── MovingEntity  (direction _dx, _dy)
 │    └── Snake
 └── Food
Game contient Snake et Food (composition) et orchestre la boucle.
```

- `settings.py` : constantes (taille de case, vitesse, dimensions de la grille et de la fenêtre).
- `entities/Game.py` : initialisation de Pygame, boucle `handle_events` → `update` → `draw`, états (`life`, `victory`), score.
- `entities/Snake.py` : corps, déplacement, croissance, collisions.
- `entities/Food.py` : position et réapparition sur une case libre.

## Tests

Les tests utilisent `unittest` (bibliothèque standard, aucune dépendance en plus) et tournent sans fenêtre (`SDL_VIDEODRIVER=dummy`).

```bash
python -m unittest discover -s tests -v
```

Ce qui est testé (17 tests) :

- déplacement d'une case par tick, changement de direction, un seul virage par tick ;
- demi-tour refusé ;
- `body()` renvoie un tuple (copie), pas la liste interne ;
- nourriture mangée : +1 au score et +1 à la longueur sur le même déplacement ;
- nourriture toujours hors du corps après réapparition ;
- collision avec le mur (le corps reste valide) et avec le corps ;
- la tête peut prendre la case libérée par la queue ;
- grille pleine : `respawn` renvoie `False` sans boucle infinie, et la partie passe en victoire ;
- état stable après GAME OVER ;
- fermeture propre (événement QUIT, touche Échap) et redémarrage avec Y.

## Réponses aux questions

### 1
Les rôles de Snake, Food et Game sont assez explicites. Snake hérite d'Entity, ce qui permet de créer le fonctionnement du serpent. Food hérite aussi d'Entity et sert à créer les différentes fonctionnalités de la nourriture. Enfin, Game permet de regrouper toutes les mécaniques du jeu en utilisant les autres classes.

### 2
Si, dans main.py, je veux faire `test = game.snake().__body`, ça ne marchera pas et j'aurai une erreur, car body est privé grâce au `__`.

### 3
L'interface partagée entre Food et Snake est la classe Entity. Le polymorphisme porte sur les méthodes update et draw.

### 4
Car Food hérite de la classe Entity, qui possède une méthode update.

### 5
MovingEntity sert à définir une direction pour une Entity.

### 6
Car DEFAULT_SPEED et CELL_SIZE sont des variables propres à une Entity.

### 7
On pourrait utiliser `-5` comme valeur pour obtenir un refus : il faut un entier positif.

### 8
Oui, on pourrait, mais ce serait contre-productif. Ça permet de ne pas dupliquer le code, d'avoir une bonne structure et qu'elle soit claire.


## Sources

- https://www.pygame.org/docs/
- https://www.geeksforgeeks.org/python/python-display-text-to-pygame-window/
