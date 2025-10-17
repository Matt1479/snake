from snake.board import Board
from snake.enums import Direction, InputChar
from snake.game import Game
from snake.player import Player
from snake.snake import Snake
from utils.settings import Settings


def main():
    settings: Settings = Settings(height=13, width=25, seed=None)

    game: Game = Game(
        board=Board(
            height=settings.height,
            width=settings.width,
            snake=Snake(
                [
                    (settings.mid_x() - 1, settings.mid_y()),
                    (settings.mid_x(), settings.mid_y()),
                ],
                Direction.RIGHT,
            ),
            seed=settings.seed,
        ),
        player=Player(),
    )
    game.play()

    if game.player.key_pressed != InputChar.ESC.value:
        print("Score:", game.score)


if __name__ == "__main__":
    main()
