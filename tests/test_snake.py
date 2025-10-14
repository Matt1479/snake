from snake.enums import Direction
from snake.snake import Snake


def test_snake_init():
    snake = Snake(
        init_body=[
            (0, 0),
            (1, 0)
        ],
        init_direction=Direction.RIGHT
    )
    assert snake.body == [(0, 0), (1, 0)] and snake.direction == Direction.RIGHT


def test_snake_take_step():
    snake = Snake(
        init_body=[
            (0, 0),
            (1, 0),
            (2, 0)
        ],
        init_direction=Direction.RIGHT
    )
    
    snake.take_step((3, 0))
    assert snake.body == [(1, 0), (2, 0), (3, 0)]


def test_snake_set_direction():
    snake = Snake(
        init_body=[(0, 0), (1, 0)],
        init_direction=Direction.RIGHT
    )
    
    snake.set_direction(Direction.LEFT)
    assert snake.direction == Direction.LEFT


def test_head():
    snake = Snake(
        init_body=[(0, 0), (1, 0)],
        init_direction=Direction.RIGHT
    )

    assert snake.head() == (1, 0)
