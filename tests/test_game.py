from snake.enums import Direction
from snake.snake import Snake
from snake.game import Game


def test_game_init():
    game = Game(height=10, width=20, snake=Snake([(1, 0), (0, 0)], Direction.RIGHT))
    assert game.height == 10 and game.width == 20


def test_board_matrix():
    game = Game(height=2, width=4, snake=Snake([(1, 0), (0, 0)], Direction.RIGHT))
    assert game.board_matrix() == [
        [Game.BODY, Game.HEAD, Game.EMPTY, Game.EMPTY],
        [Game.EMPTY, Game.EMPTY, Game.EMPTY, Game.EMPTY],
    ]


def test_board_matrix_str():
    game = Game(
        height=6, width=12, snake=Snake([(2, 0), (1, 0), (0, 0)], Direction.RIGHT)
    )

    B, H = Game.DISPLAY_CHARS[Game.BODY], Game.DISPLAY_CHARS[Game.HEAD]
    assert (
        game.board_matrix_str()
        =="+------------+\n"
        + "|{}{}{}         |\n".format(B, B, H)
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "+------------+\n"
    )
