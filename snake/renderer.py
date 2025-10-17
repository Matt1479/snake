from snake.board import Board


class Renderer:
    """
    View: Displays game state.

    Responsibilities:
    - Take the `Board` and render it (to terminal, GUI, etc.)
    - Manage `Board`'s `matrix` formatting and visual representation

    Methods:
    - board_matrix_str
    - render
    """

    DISPLAY_CHARS: dict[int, str] = {
        Board.EMPTY: " ",
        Board.BODY: "O",
        Board.HEAD: "X",
        Board.APPLE: "*"
    }
    
    @classmethod
    def board_matrix_str(cls, board: Board):
        """Return a string representation of board matrix."""
        matrix: list[list[int]] = board.matrix()
        out: str = ""

        top_bottom: str = "+" + "-" * board.width + "+"
        out += top_bottom + "\n"

        # For every row
        for y in range(0, board.height):
            line: str = "|"

            # For every column
            for x in range(0, board.width):
                cell: int = matrix[y][x]
                line += Renderer.DISPLAY_CHARS[cell]

            line += "|"
            out += line + "\n"

        out += top_bottom + "\n"

        return out

    @classmethod
    def render(cls, board: Board):
        """Print the board to the terminal."""
        print(cls.board_matrix_str(board), end="")
