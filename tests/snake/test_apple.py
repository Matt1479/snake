from snake.apple import Apple


def test_init():
    apple = Apple(position=(0, 0))
    assert apple.position == (0, 0)
