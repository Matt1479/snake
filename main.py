import argparse
import sys

from snake.board import Board
from snake.enums import Direction, InputChar
from snake.game import Game
from snake.player import Player
from snake.snake import Snake
from tabulate import tabulate
from utils.json_repository import JsonRepository
from utils.message import Message
from utils.settings import Settings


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
        "-ht", "--height", default=15, help="Board's height.", type=int
    )
    st_group.add_argument(
        "-wd", "--width", default=30, help="Board's width.", type=int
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

    # Initialize JsonRepository (handles file IO)
    repo: JsonRepository = JsonRepository(args.save)

    # Initialize Game, Board, Player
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

    # Print greeting
    Message.render(
        header="Snake", head="Welcome!", body="Press Enter to start..."
    )
    # Wait for input, e.g. enter
    input()
    
    while True:
        # Print main menu, options
        Message.render(
            header="Main Menu",
            head="Options",
            body={
                "s": "Start game",
                "v": "View high-score leaderboard",
                "e": "Exit"
            }
        )

        # Get input from the user and make a decision based on it
        match input("Your choice: ").lower():
            case "s":
                # Print game instructions, options
                Message.render(
                    header="How to Play",
                    body=[
                        "Eat as many apples as you can without running into your tail.",
                        "",
                        "Use W, S, A, D to move up, down, left, or right.",
                        "Press ESC to exit the game.",
                        "",
                        "Press Enter to start..."
                    ]
                )
                # Wait for input, e.g. enter
                input()

                game.play()

                if game.score > 0:
                    # Add & Save
                    repo.add(game.score)
                    repo.save_to_file()

                if game.player.key_pressed == InputChar.ESC.value:
                    break

                # Print game over message
                Message.render(
                    header="Game Over",
                    body=[
                        f"Score: {game.score}",
                        "",
                        "Press Enter to return to the main menu"
                    ]
                )

                # Reset game state
                game.score = 0
                game.board.snake = Snake(
                    [
                        (settings.mid_x() - 1, settings.mid_y()),
                        (settings.mid_x(), settings.mid_y()),
                    ],
                    Direction.RIGHT,
                )

                # Wait for input, e.g. enter
                input()
            
            case "v":
                Message.render(
                    header="High Scores",
                    body=[
                        tabulate(
                            # Sort by score
                            sorted(
                                repo.games,
                                key=lambda g: (
                                    g["score"] if isinstance(g, dict) else 0
                                ),
                                reverse=True,
                            ),
                            headers="keys",
                            tablefmt="grid",
                        ),
                        "",
                        "Press Enter to return to the main menu",
                    ],
                )
                # Wait for input, e.g. enter
                input()
            
            case "e":
                break
            
            case _:
                print("Invalid option.")

    # Print exit message
    Message.render(
        header="Goodbye !",
        body="Thanks for using Snake!"
    )

    # Success
    sys.exit(0)


if __name__ == "__main__":
    main()
