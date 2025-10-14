from snake.snake import Snake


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

    DISPLAY_CHARS: dict[int, str] = {
        EMPTY: " ",
        BODY: "O",
        HEAD: "X"
    }

    def __init__(self, height: int, width: int, snake: Snake) -> None:
        self.height: int = height
        self.width: int = width
        self.snake: Snake = snake

    def board_matrix(self) -> list[list[int]]:
        """Return a 2D matrix representing the `Game`'s board."""

        matrix: list[list[int]] = [
            [Game.EMPTY for _ in range(0, self.width)] for _ in range(0, self.height)
        ]

        # Add `Snake`'s body to the board
        for x, y in self.snake.body:
            matrix[y][x] = Game.BODY

        # Add `Snake`'s head to the board
        x, y = self.snake.head()
        matrix[y][x] = Game.HEAD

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

    def render(self) -> None:
        """Prints game state to the terminal."""
        print(self.board_matrix_str(), end="")
