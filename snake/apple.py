class Apple:
    """
    Model (data).

    Responsible for storing `Apple`'s position on the board.
    """

    def __init__(self, position: tuple[int, int]):
        self.position = position
