from snake.apple import Apple
from snake.board import Board
from snake.enums import Direction, InputChar
from snake.game import Game
from snake.player import Player
from snake.snake import Snake


def test_init():
    game = Game(
        board=Board(
            height=10, width=20, snake=Snake([(0, 0), (1, 0)], Direction.RIGHT)
        ),
        player=Player(),
    )
    assert game.score == 0


def test_update_esc_exit():
    game = Game(
        board=Board(
            height=6, width=12, snake=Snake([(0, 0), (1, 0)], Direction.UP)
        ),
        player=Player(),
    )

    game.player.process_input(ch=InputChar.ESC.value)
    assert not game.update()


def test_update_snake_position():
    game = Game(
        board=Board(
            height=6, width=12, snake=Snake([(0, 0), (1, 0)], Direction.UP)
        ),
        player=Player(),
    )

    game.player.process_input(ch=InputChar.RIGHT.value)
    assert game.update()

    assert game.board.snake.body == [(1, 0), (2, 0)]


def test_update_game_over():
    game = Game(
        board=Board(
            height=6, width=12,
            snake=Snake([
                (0, 0), (1, 0), (2, 0),
                (3, 0), (3, 1), (3, 2), (2, 2),
                (1, 2), (1, 1)
            ], Direction.UP)
        ),
        player=Player(),
    )

    game.player.process_input(ch=InputChar.UP.value)
    assert not game.update()


def test_update_generate_apple_extend_body():
    game = Game(
        board=Board(
            height=6, width=12,
            snake=Snake([
                (0, 0), (1, 0), (2, 0)
            ], Direction.RIGHT),
            apple=Apple(position=(3, 0))
        ),
        player=Player(),
    )

    game.player.process_input(ch=InputChar.RIGHT.value)
    assert game.update()
    assert game.board.apple is not None and game.board.apple.position != (3, 0)
    assert len(game.board.snake.body) == 4


def test_update_increment_score():
    game = Game(
        board=Board(
            height=6, width=12,
            snake=Snake([
                (0, 0), (1, 0), (2, 0)
            ], Direction.RIGHT),
            apple=Apple(position=(3, 0))
        ),
        player=Player(),
    )
    assert game.score == 0

    game.player.process_input(ch=InputChar.RIGHT.value)
    assert game.update() and game.score == 1
