from snake.enums import Direction


class Snake:
    """
    Model (data).

    Responsible for storing `Snake`'s location on the board and which direction
    it is heading.
    """

    def __init__(self, init_body: list[tuple[int, int]], init_direction: Direction):
        self.body: list[tuple[int, int]] = init_body
        self.direction: Direction = init_direction
    
    def extend_body(self, position: tuple[int, int]):
        """Extend body by `position`."""
        self.body.insert(0, position)

    def head(self):
        """Return the position of the head (end) of the `Snake`'s `body`."""
        return self.body[-1]
    
    def set_direction(self, direction: Direction):
        self.direction = direction
        
    def take_step(self, position: tuple[int, int]):
        """
        Add `position` to the end of the list (`Snake`'s body).
        Remove the element at the start of list.
        
        Refactored to follow Queue's FIFO principle.
        """

        # self.body = self.body[1:] + [position]

        # Add to the end (top of list)
        self.body.append(position)

        # Remove from the start of list
        self.body.pop(0)
