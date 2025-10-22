import pytest

from utils.message import Message


def test_body_str_as_str():
    assert Message.body_str("hello") == "hello\n"


def test_body_str_as_list_of_str():
    assert Message.body_str(["hello", "world", "!"]) == (
        "hello" + "\n" +
        "world" + "\n" +
        "!" + "\n"
    )


def test_body_str_as_dict():
    assert (
        Message.body_str(
            {
                "n": "New game",
                "l": "Load game",
                "v": "View high-score leaderboard",
                "e": "Exit",
            }
        )
        == "n: New game\n"
        + "l: Load game\n"
        + "v: View high-score leaderboard\n"
        + "e: Exit\n"
    )


def test_body_str_invalid_type():
    with pytest.raises(TypeError):
        Message.body_str(0000) # type: ignore


def test_head_str():
    assert Message.head_str("hello") == "=====\n" + "hello\n" + "=====\n"


def test_render_invalid_type():
    with pytest.raises(ValueError):
        Message.render()
