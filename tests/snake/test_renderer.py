from snake.apple import Apple
from snake.board import Board
from snake.enums import Direction
from snake.renderer import Renderer
from snake.snake import Snake


def test_board_matrix_str():
    board = Board(
        height=6, width=12,
        snake=Snake([(0, 0), (1, 0), (2, 0)], Direction.RIGHT),
        apple=Apple(position=(3, 0))
    )

    A = Renderer.DISPLAY_CHARS[Board.APPLE]
    B = Renderer.DISPLAY_CHARS[Board.BODY]
    H = Renderer.DISPLAY_CHARS[Board.HEAD]
    
    assert (
        Renderer.board_matrix_str(board)
        =="+------------+\n"
        + "|{}{}{}{}        |\n".format(B, B, H, A)
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "|            |\n"
        + "+------------+\n"
    )
