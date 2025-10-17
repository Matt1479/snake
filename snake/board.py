import random
from snake.apple import Apple
from snake.snake import Snake
from typing import Union


class Board:
    """
    Model (data): Stores game state.

    Responsibilities:
    - Manage positions of `Snake` and `Apple`
    - Provide a matrix representation of the current state

    Methods:
    - __init__
    - generate_apple
    - matrix
    - next_position
    """

    EMPTY: int = 0
    BODY: int = 1
    HEAD: int = 2
    APPLE: int = 3

    def __init__(
        self,
        height: int,
        width: int,
        snake: Snake,
        apple: Apple | None = None,
        seed: Union[int, float, str, bytes, bytearray, None] = None,
    ):
        self.height = height
        self.width = width
        self.snake = snake
        self.apple = apple
        # Initialize pseudo-random number generator
        random.seed(seed)

    def generate_apple(self):
        """Place an `Apple` randomly on the board, not on `Snake`."""
        while True:
            rand_pos = (
                random.randint(0, self.width - 1),
                random.randint(0, self.height - 1),
            )

            if rand_pos not in self.snake.body:
                self.apple = Apple(position=rand_pos)
                break

    def matrix(self) -> list[list[int]]:
        """Return a 2D matrix representation of the `Board`."""

        m = [[Board.EMPTY for _ in range(0, self.width)] for _ in range(0, self.height)]

        # Add `Snake`'s body to the board
        for x, y in self.snake.body:
            m[y][x] = Board.BODY

        # Add `Snake`'s head to the board
        hx, hy = self.snake.head()
        m[hy][hx] = Board.HEAD

        if self.apple is not None:
            # Add `Apple` to the board
            ax, ay = self.apple.position
            m[ay][ax] = Board.APPLE

        return m

    def next_position(
        self, position: tuple[int, int], step: tuple[int, int]
    ) -> tuple[int, int]:
        """Return the wrapped-around next position."""
        return (
            (position[0] + step[0]) % self.width,
            (position[1] + step[1]) % self.height,
        )
