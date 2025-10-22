import argparse
import sys

from snake.board import Board
from snake.enums import Direction, InputChar
from snake.game import Game
from snake.player import Player
from snake.snake import Snake
from utils.message import Message
from utils.settings import Settings


MENU_OPTIONS = {
    "start": {
        "n": "New game",
        "l": "Load game",
        "v": "View high-score leaderboard",
        "e": "Exit"
    }
}


def main():
    # Initialize argparse.ArgumentParser
    parser = argparse.ArgumentParser(
        prog="Snake",
        description="Control a snake in a grid. "
        + "Try to eat as many apples as possible "
        + "without crashing into your own tail.",
    )

    # Saves.json
    parser.add_argument(
        "-sv",
        "--save",
        default="saves.json",
        help="A JSON file used for storing data."
    )

    # Settings argument group: height, width, seed
    st_group = parser.add_argument_group("settings")
    st_group.add_argument(
        "-ht", "--height", default=13, help="Board's height.", type=int
    )
    st_group.add_argument(
        "-wd", "--width", default=25, help="Board's width.", type=int
    )
    st_group.add_argument(
        "-sd",
        "--seed",
        default=None,
        help="A number used to initialize a pseudo-random number generator.",
        type=str,
    )

    # Get command-line args
    args = parser.parse_args()

    # Initialize settings
    settings: Settings = Settings(
        height=args.height,
        width=args.width,
        seed=args.seed
    )

    # Print greeting
    Message.render(
        header="Snake", head="Welcome to Snake!", body="Press Enter to start..."
    )
    input()

    # Print start menu, options
    Message.render(
        header="Start Menu",
        head="Options",
        body=MENU_OPTIONS["start"]
    )
    
    # Get input from the user and make a decision based on it
    match input("Your choice: ").lower():
        case "n":
            # TODO: Game menu

            # Initialize game
            game: Game = Game(
                board=Board(
                    height=settings.height,
                    width=settings.width,
                    snake=Snake(
                        [
                            (settings.mid_x() - 1, settings.mid_y()),
                            (settings.mid_x(), settings.mid_y()),
                        ],
                        Direction.RIGHT,
                    ),
                    seed=settings.seed,
                ),
                player=Player(),
            )
            game.play()

            if game.player.key_pressed != InputChar.ESC.value:
                print("Score:", game.score)
        
        case "l":
            # TODO: Load game
            ...
        
        case "v":
            # TODO: View high-score leaderboard
            ...
        
        case "e":
            # TODO: Exit
            ...
        
        case _:
            # TODO: Default
            ...
    
    # Success
    sys.exit(0)


if __name__ == "__main__":
    main()
