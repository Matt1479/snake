from snake.enums import InputChar
from snake.player import Player


def test_process_input():
    player = Player()

    player.process_input(ch=InputChar.UP.value)
    assert player.key_pressed == InputChar.UP.value
