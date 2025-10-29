import json
import os

from typing import Any


class JsonRepository:
    """
    TODO
    Handles CRUD operations on a JSON file.

    Methods:
    
    File I/O:
        - load_from_file()              READ
        - save_to_file()                CREATE

    Operations on data:
        - add(game)                     CREATE
        - delete(id)                    DELETE
        - update(id)                    UPDATE

    Getters:
        - get(id)                       READ
        - get_all()                     READ
        - get_new_id()                  READ
    """

    def __init__(self, filename: str):
        self.filename = filename
        self.games = self.load_from_file()
    
    def load_from_file(self) -> list[dict[str, Any]]:
        """Load data (in JSON format) from a file, and return it."""
        if not os.path.exists(self.filename):
            return []

        with open(self.filename, "r", encoding="utf-8") as f:
            try:
                # Convert (deserialize) `f` (file containing JSON document) to a Python object
                return json.load(f)
            except json.JSONDecodeError:
                print("Not a valid JSON document.")
                return []
    
    def save_to_file(self) -> bool:
        """Save data to a file."""
        if not os.path.exists(self.filename):
            return False

        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.games, f, indent=4, sort_keys=True)
        
        return True
