from easy_getch import getch
from typing import Any, Union


class Player:
    """
    Controller: Input handling.

    Asks the player (or AI) for their next move.

    Methods:
    - __init__
    - process_input
    """

    def __init__(self):
        self.key_pressed: str = ""

    def process_input(self, ch: str | None = None):
        """Process player input. Execute every frame before update()."""
        if ch is None:
            raw: Union[str, Any, bytes] = getch()
            
            if isinstance(raw, bytes):
                ch = raw.decode("utf-8").upper()
            elif isinstance(raw, str):
                ch = raw.upper()
            else:
                ch = str(raw).upper()

        self.key_pressed = ch
