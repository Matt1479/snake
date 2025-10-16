from easy_getch import getch
import random
from snake.apple import Apple
from snake.enums import Direction, InputChar
from snake.snake import Snake
from typing import Any, Union


class Game:
    """
    View + Controller

    Responsible for:
    - Executing the game
    - Get input from the player
    - Display the board
    - Keep track of point totals
    - Manage everything else that our program does

    As our program gets longer and more complex, we'll start breaking parts of
    `Game`s functionality off into new classes, e.g.:
    - `Renderer` will be responsible for displaying the `Game` state
        - Rendering will happen in 2 phases:
            - Phase 1: Construct a 2D matrix which represents the game's board
            - Phase 2: 0. Format this matrix, and 1. print it to the terminal
    - `Player` will be responsible for asking the player (or AI) for their next move
    - `Board` will be responsible for managing the positions of our `Snake`s and `Apple`s
    """

    EMPTY: int = 0
    BODY: int = 1
    HEAD: int = 2
    APPLE: int = 3

    DISPLAY_CHARS: dict[int, str] = {
        EMPTY: " ",
        BODY: "O",
        HEAD: "X",
        APPLE: "*"
    }

    def __init__(
        self,
        height: int,
        width: int,
        snake: Snake,
        seed: Union[int, float, str, bytes, bytearray, None]=None,
        apple: Apple | None=None
    ):
        self.height: int = height
        self.width: int = width
        self.snake: Snake = snake

        self.key_pressed: str = ""

        # Initialize pseudo-random number generator
        random.seed(seed)
        
        self.apple: Apple | None = apple
        self.score: int = 0

    def board_matrix(self) -> list[list[int]]:
        """Return a 2D matrix representing the `Game`'s board."""

        matrix: list[list[int]] = [
            [Game.EMPTY for _ in range(0, self.width)] for _ in range(0, self.height)
        ]

        # Add `Snake`'s body to the board
        for snk_x, snk_y in self.snake.body:
            matrix[snk_y][snk_x] = Game.BODY

        # Add `Snake`'s head to the board
        snk_head_x, snk_head_y = self.snake.head()
        matrix[snk_head_y][snk_head_x] = Game.HEAD

        if self.apple is not None:
            # Add `Apple` to the board
            apl_x, apl_y = self.apple.position
            matrix[apl_y][apl_x] = Game.APPLE

        return matrix

    def board_matrix_str(self) -> str:
        """Return a string representation of board matrix."""
        matrix: list[list[int]] = self.board_matrix()
        board: str = ""

        top_and_bottom_border: str = "+" + "-" * self.width + "+"
        board += top_and_bottom_border + "\n"

        # For every row
        for y in range(0, self.height):
            line: str = "|"

            # For every column
            for x in range(0, self.width):
                cell: int = matrix[y][x]
                line += Game.DISPLAY_CHARS[cell]

            line += "|"
            board += line + "\n"

        board += top_and_bottom_border + "\n"

        return board


    def generate_apple(self):
        """Generate an `Apple` in a pseudo-random position
        (which is not in the `Snake`'s `body`) on the board."""

        while True:
            rand_pos = (
                random.randint(0, self.width-1),
                random.randint(0, self.height-1)
            )

            if rand_pos not in self.snake.body:
                break
        
        self.apple = Apple(position=rand_pos)

    def next_position(
        self, position: tuple[int, int], step: tuple[int, int]
    ) -> tuple[int, int]:
        """Calculate next position with position + step."""
        
        return (
            (position[0] + step[0]) % self.width,
            (position[1] + step[1]) % self.height
        )

    def process_input(self, ch: str | None = None):
        """Process player input. Execute every frame before update()."""
        if not ch:
            # Get input from the player
            raw: Union[str, Any, bytes] = getch()

            if isinstance(raw, bytes):
                ch = raw.decode("utf-8").upper()
            elif isinstance(raw, str):
                ch = raw.upper()
            else:
                ch = str(raw).upper()

        # Assign `ch` to key pressed this frame
        self.key_pressed = ch

    def play(self):
        """
        Induce an infinite game loop:
            Step 1: PROCESS INPUT
                If "ESC" pressed:
                    EXIT
            Step 2: UPDATE GAME STATE
            Step 3: RENDER
        """
        self.generate_apple()
        self.render()

        while True:
            self.process_input()

            if not self.update():
                break

            self.render()

    def render(self):
        """Print game state to the terminal."""
        print(self.board_matrix_str(), end="")

    def update(self) -> bool:
        """Update game state. Execute every frame after process_input()."""
        # If "ESC" key was pressed, exit
        if self.key_pressed == InputChar.ESC.value:
            return False

        # Player movement - change direction based on input
        if (
            self.key_pressed == InputChar.UP.value
            and self.snake.direction != Direction.DOWN
        ):
            self.snake.set_direction(Direction.UP)

        elif (
            self.key_pressed == InputChar.RIGHT.value
            and self.snake.direction != Direction.LEFT
        ):
            self.snake.set_direction(Direction.RIGHT)

        elif (
            self.key_pressed == InputChar.DOWN.value
            and self.snake.direction != Direction.UP
        ):
            self.snake.set_direction(Direction.DOWN)

        elif (
            self.key_pressed == InputChar.LEFT.value
            and self.snake.direction != Direction.RIGHT
        ):
            self.snake.set_direction(Direction.LEFT)

        self.snake.take_step(
            position=self.next_position(self.snake.head(), self.snake.direction.value)
        )

        # If `Snake`'s `head` overlaps with its `body`, then it's game over
        if self.snake.head() in self.snake.body[0:-1]:
            return False

        # If Snake's head overlaps with an Apple
        if self.apple is not None and (self.snake.head() == self.apple.position):
            # Remove Apple and generate a new one in a new random location
            self.generate_apple()

            # Extend the `Snake`'s `body` by return value of `next_position`
            self.snake.extend_body(
                position=self.next_position(
                    self.snake.body[0],
                    (-self.snake.direction.value[0], -self.snake.direction.value[1]),
                )
            )

            # Increment score by 1
            self.score += 1

        # RESET
        self.key_pressed = ""

        return True
