from snake.apple import Apple
from snake.enums import InputChar, Direction
from snake.snake import Snake
from snake.game import Game


def test_init():
    game = Game(height=10, width=20, snake=Snake([(0, 0), (1, 0)], Direction.RIGHT))
    assert game.height == 10 and game.width == 20


def test_board_matrix():
    game = Game(
        height=2, width=4,
        snake=Snake([(0, 0), (1, 0)], Direction.RIGHT),
        apple=Apple(position=(2, 0))
    )
    assert game.board_matrix() == [
        [Game.BODY, Game.HEAD, Game.APPLE, Game.EMPTY],
        [Game.EMPTY, Game.EMPTY, Game.EMPTY, Game.EMPTY],
    ]


def test_board_matrix_str():
    game = Game(
        height=6, width=12,
        snake=Snake([(0, 0), (1, 0), (2, 0)], Direction.RIGHT),
        apple=Apple(position=(3, 0))
    )

    A = Game.DISPLAY_CHARS[Game.APPLE]
    B = Game.DISPLAY_CHARS[Game.BODY]
    H = Game.DISPLAY_CHARS[Game.HEAD]
    
    assert (
        game.board_matrix_str()
        =="+------------+\n"
        + "|{}{}{}{}        |\n".format(B, B, H, A)
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "+------------+\n"
    )


def test_generate_apple():
    game = Game(
        height=6,
        width=12,
        snake=Snake([(0, 0), (1, 0)], Direction.RIGHT),
        seed=0
    )

    game.generate_apple()
    assert game.apple is not None
    assert game.apple.position not in game.snake.body


def test_next_position():
    game = Game(
        height=2,
        width=4,
        snake=Snake([(0, 0), (1, 0)], Direction.RIGHT)
    )

    # Regular case
    assert game.next_position((1, 0), (1, 0)) == (2, 0)
    # Top edge to bottom edge
    assert game.next_position((0, 0), (0, 1)) == (0, 1)
    # Right edge to left edge
    assert game.next_position((3, 0), (1, 0)) == (0, 0)
    # Bottom edge to top edge
    assert game.next_position((0, 1), (0, 1)) == (0, 0)
    # Left edge to right edge
    assert game.next_position((0, 0), (-1, 0)) == (3, 0)


def test_process_input():
    game = Game(height=6, width=12, snake=Snake([(0, 0), (1, 0)], Direction.RIGHT))

    game.process_input(ch=InputChar.UP.value)
    assert game.key_pressed == InputChar.UP.value


def test_update_esc_exit():
    game = Game(height=6, width=12, snake=Snake([(0, 0), (1, 0)], Direction.UP))

    game.process_input(ch=InputChar.ESC.value)
    assert not game.update()


def test_update_snake_position():
    game = Game(height=6, width=12, snake=Snake([(0, 0), (1, 0)], Direction.UP))

    game.process_input(ch=InputChar.RIGHT.value)
    assert game.update()

    assert game.snake.body == [(1, 0), (2, 0)]


def test_update_game_over():
    game = Game(
        height=6, width=12,
        snake=Snake([
            (0, 0), (1, 0), (2, 0),
            (3, 0), (3, 1), (3, 2), (2, 2),
            (1, 2), (1, 1)
        ], Direction.UP)
    )

    game.process_input(ch=InputChar.UP.value)
    assert not game.update()


def test_update_generate_apple_extend_body():
    game = Game(
        height=6, width=12,
        snake=Snake([(0, 0), (1, 0), (2, 0)], Direction.RIGHT),
        apple=Apple(position=(3, 0))
    )

    game.process_input(ch=InputChar.RIGHT.value)
    assert game.update()
    assert game.apple is not None and game.apple.position != (3, 0)
    assert len(game.snake.body) == 4


def test_update_increment_score():
    game = Game(
        height=6, width=12,
        snake=Snake([(0, 0), (1, 0), (2, 0)], Direction.RIGHT),
        apple=Apple(position=(3, 0))
    )
    assert game.score == 0

    game.process_input(ch=InputChar.RIGHT.value)
    assert game.update() and game.score == 1
