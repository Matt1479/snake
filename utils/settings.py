class Settings:
    def __init__(
        self,
        height: int,
        width: int,
        seed: int | float | str | bytes | bytearray | None = None,
    ):
        self.height = height
        self.width = width
        self.seed = seed
    
    def mid_x(self) -> int:
        """Return middle position on x axis, zero-indexed."""
        return (self.width - 1) // 2
    
    def mid_y(self) -> int:
        """Return middle position on y axis, zero-indexed."""
        return (self.height - 1) // 2
