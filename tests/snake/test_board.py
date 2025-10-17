from snake.apple import Apple
from snake.board import Board
from snake.enums import Direction
from snake.snake import Snake


def test_init():
    board = Board(height=10, width=20, snake=Snake([(0, 0), (1, 0)], Direction.RIGHT))
    assert board.height == 10 and board.width == 20


def test_matrix():
    board = Board(
        height=2, width=4,
        snake=Snake([(0, 0), (1, 0)], Direction.RIGHT),
        apple=Apple(position=(2, 0))
    )
    assert board.matrix() == [
        [Board.BODY, Board.HEAD, Board.APPLE, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
    ]


def test_generate_apple():
    board = Board(
        height=6,
        width=12,
        snake=Snake([(0, 0), (1, 0)], Direction.RIGHT)
    )

    board.generate_apple()
    assert board.apple is not None
    assert board.apple.position not in board.snake.body


def test_next_position_wrap_around():
    board = Board(
        height=2,
        width=4,
        snake=Snake([(0, 0), (1, 0)], Direction.RIGHT)
    )

    # Regular case
    assert board.next_position((1, 0), (1, 0)) == (2, 0)
    # Top edge to bottom edge
    assert board.next_position((0, 0), (0, 1)) == (0, 1)
    # Right edge to left edge
    assert board.next_position((3, 0), (1, 0)) == (0, 0)
    # Bottom edge to top edge
    assert board.next_position((0, 1), (0, 1)) == (0, 0)
    # Left edge to right edge
    assert board.next_position((0, 0), (-1, 0)) == (3, 0)
