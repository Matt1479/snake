from snake.board import Board
from snake.enums import Direction, InputChar
from snake.player import Player
from snake.renderer import Renderer
from snake.snake import Snake


class Game:
    """
    Controller: Main controller.
    
    Manages:
    - Models: `Apple`, `Board`, `Snake`
    - View: `Renderer`
    - Controller: `Player`

    Responsibilities:
    - Run game loop
    - Keep track of `Board` (`Apple`, `Snake`), `Player`, and `score`
    - Handle updates
    - Handle rendering

    Methods:
    - __init__
    - play
    - update
    """

    def __init__(self, board: Board, player: Player):
        self.board = board
        self.player = player
        self.score: int = 0

    def play(self):
        """
        Induce an infinite game loop:
            Step 1: PROCESS INPUT
                If "ESC" pressed:
                    EXIT
            Step 2: UPDATE GAME STATE
            Step 3: RENDER
        """
        self.board.generate_apple()
        Renderer.render(self.board)

        while True:
            self.player.process_input()

            if not self.update():
                break

            Renderer.render(self.board)

    def update(self) -> bool:
        """Update game state. Execute every frame after processing input."""
        key: str = self.player.key_pressed
        snake: Snake = self.board.snake

        # ESC to exit
        if key == InputChar.ESC.value:
            return False

        # Player movement - change direction based on input
        if key == InputChar.UP.value and snake.direction != Direction.DOWN:
            snake.set_direction(Direction.UP)

        elif key == InputChar.RIGHT.value and snake.direction != Direction.LEFT:
            snake.set_direction(Direction.RIGHT)

        elif key == InputChar.DOWN.value and snake.direction != Direction.UP:
            snake.set_direction(Direction.DOWN)

        elif key == InputChar.LEFT.value and snake.direction != Direction.RIGHT:
            snake.set_direction(Direction.LEFT)

        # Take step / move snake
        next_position = self.board.next_position(snake.head(), snake.direction.value)
        snake.take_step(position=next_position)

        # Game over if head hits body
        if snake.head() in snake.body[0:-1]:
            return False

        # Apple collision
        if self.board.apple is not None and (snake.head() == self.board.apple.position):
            self.board.generate_apple()

            snake.extend_body(
                position=self.board.next_position(
                    snake.body[0],
                    (-snake.direction.value[0], -snake.direction.value[1]),
                )
            )
            
            self.score += 1

        # RESET
        self.player.key_pressed = ""

        return True
