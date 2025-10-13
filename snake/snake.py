from snake.enums import Direction


class Snake:
    """
    Model

    Responsible for storing `Snake`'s location on the board and which direction
    it is heading.
    """

    def __init__(self, init_body: list[tuple[int, int]], init_direction: Direction):
        self.body: list[tuple[int, int]] = init_body
        self.direction: Direction = init_direction
    

    def take_step(self, position: tuple[int, int]):
        """Add `position` to the front of the `Snake`'s `body.
        Pop off the back position."""
        
        # self.body = [position] + self.body[0:-1]

        self.body.insert(0, position)
        self.body.pop()
    
    def set_direction(self, direction: Direction):
        self.direction = direction
    
    def head(self):
        """Return the position of the front of the `Snake`'s `body`."""
        return self.body[0]    
