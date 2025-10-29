from datetime import datetime
import json
import os

from typing import Any


class JsonRepository:
    """
    Handles CRUD operations on a JSON file.

    Methods:
    
        File I/O:
            - load_from_file()          READ
            - save_to_file()            CREATE

        Operations on data:
            - add(game)                 CREATE
            - delete(id)                DELETE
            - update(id)                UPDATE

        Getters:
            - get(id)                   READ
            - get_all()                 READ
            - get_new_id()              READ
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

    def add(self, score: int):
        """Add `game` to `self.games`."""
        if not self.games:
            self.games = []
        
        self.games.append({
            "date": datetime.now().strftime("%Y-%m-%d"),
            "id": self.get_new_id(),
            "score": score
        })
    
    def delete(self, id: int) -> dict[str, Any] | None:
        """Delete a `game` by `id` and return it. If it doesn't exist, return None."""
        for game in self.games:
            if game["id"] == id:
                tmp = {
                    "date": game["date"],
                    "id": game["id"],
                    "score": game["score"]
                }

                self.games.remove(game)
                
                return tmp
        
        return None
    
    def update(self, id: int, score: int) -> dict[str, Any] | None:
        """
        Update a `game`'s `score` by `id` and return it.
        If it doesn't exist, return None.
        """
        for game in self.games:
            if game["id"] == id:
                game["score"] = score
                return game
        
        return None
    
    def get(self, id: int) -> dict[str, Any] | None:
        """Return `game` if it exists, else None."""
        for game in self.games:
            if game["id"] == id:
                return game
        
        return None

    def get_all(self) -> list | list[dict[str, Any]]:
        """Return `self.games` or an empty list if no `self.games`."""
        if not self.games or len(self.games) == 0:
            return []
        
        return self.games
    
    def get_new_id(self) -> int:
        """Return 1 + highest game id, or 0 if no `self.games`."""
        if not self.games or len(self.games) == 0:
            return 0
        
        return 1 + max([game["id"] for game in self.games])
