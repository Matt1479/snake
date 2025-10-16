from utils.settings import Settings


def test_init():
    settings = Settings(height=2, width=4, seed=None)
    assert settings.height == 2 and settings.width == 4 and settings.seed is None


def test_mid_x_pass_float_return_int():
    settings = Settings(height=10, width=20, seed=None)
    # (19 // 2) == 9
    assert settings.mid_x() == 9


def test_mid_x_pass_int_return_int():
    settings = Settings(height=13, width=25, seed=None)
    # (24 // 2) == 12
    assert settings.mid_x() == 12


def test_mid_y_pass_float_return_int():
    settings = Settings(height=10, width=20, seed=None)
    # (9 // 2) == 4
    assert settings.mid_y() == 4


def test_mid_y_pass_int_return_int():
    settings = Settings(height=13, width=25, seed=None)
    # (13 // 2) == 6
    assert settings.mid_y() == 6
