from datetime import datetime
from utils.json_repository import JsonRepository

TESTS_DATA_DIR = "tests/data"


def test_init():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/empty.json")
    assert repo.filename == f"{TESTS_DATA_DIR}/empty.json"


def test_load_from_file_non_existent():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/nonexistent.json")
    assert repo.games == []


def test_load_from_file_empty():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/empty.json")
    assert repo.games == []


def test_load_from_file_invalid():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/invalid.json")
    assert repo.games == []


def test_load_from_file_valid():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/valid.json")
    assert repo.games == [
        {
            "date": "1970-01-01",
            "id": 0,
            "score": 1
        }
    ]


def test_save_to_file_nonexistent():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/nonexistent.json")
    # Overwrite
    repo.games = [{"date": "1970-01-01", "id": 0, "score": 5}]

    # File does not exist
    assert not repo.save_to_file()


def test_save_to_file_success():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")

    # Overwrite
    repo.games = [{"date": "1970-01-01", "id": 0, "score": 5}]

    # Make sure we were successful
    assert repo.save_to_file()

    # Open again
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")
    assert repo.games == [{"date": "1970-01-01", "id": 0, "score": 5}]


def test_add():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/empty.json")
    # Make sure it's an empty list
    assert repo.games == []

    # Add a game
    repo.add(score=5)

    # Make sure it was added
    assert repo.games == [{
        "date": datetime.now().strftime("%Y-%m-%d"),
        "id": 0,
        "score": 5
    }]

    # Add a game, again
    repo.add(score=10)

    # Make sure both were added
    assert repo.games == [
        {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "id": 0,
            "score": 5
        },
        {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "id": 1,
            "score": 10
        }
    ]


def test_delete_invalid():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/empty.json")
    assert repo.games == []

    assert repo.delete(id=0) is None


def test_delete_valid():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")
    assert repo.games == [{"date": "1970-01-01", "id": 0, "score": 5}]

    assert repo.delete(id=0) == {"date": "1970-01-01", "id": 0, "score": 5}
    assert repo.games == []


def test_update_invalid():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/empty.json")
    assert repo.games == []

    assert repo.update(0, 10) is None


def test_update_valid():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")
    assert repo.games == [{"date": "1970-01-01", "id": 0, "score": 5}]

    assert repo.update(0, 10) == {"date": "1970-01-01", "id": 0, "score": 10}


def test_get_returns_none():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")

    assert repo.get(10) is None


def test_get_returns_dictionary():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")

    assert repo.get(0) == {"date": "1970-01-01", "id": 0, "score": 5}


def test_get_all_returns_empty_list():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/empty.json")

    # Overwrite
    repo.games = []
    assert repo.get_all() == []


def test_get_all_returns_list_of_dictionaries():
    data = [
        {"date": "1970-01-01", "id": 0, "score": 5},
        {"date": "1970-01-02", "id": 1, "score": 10}
    ]

    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")
    # Overwrite
    repo.games = data
    assert repo.get_all() == data


def test_get_new_id_zero():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")

    # Overwrite
    repo.games = []

    assert repo.get_new_id() == 0


def test_get_new_id_increment():
    repo = JsonRepository(f"{TESTS_DATA_DIR}/saves.json")

    # Overwrite
    repo.games = [
        {"date": "1970-01-01", "id": 0, "score": 5},
        {"date": "1970-01-02", "id": 1, "score": 10}
    ]

    assert repo.get_new_id() == 2
