# Snake

A **command-line version** of the game **Snake**, written in Python
using **Object-Oriented Programming (OOP)** and **Test-Driven Development (TDD)** principles.

Check out my [notes](NOTES.md).

## Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
    - [Command-Line Options](#command-line-options)
    - [In-Game Features](#in-game-features)
- [Gameplay](#gameplay)
- [File Structure](#file-structure)
- [Getting Started](#getting-started)
    - [Installation](#installation)
- [Usage](#usage)
    - [Examples](#examples)
- [Testing](#testing)
- [References](#references)
- [License](#license)

## About the Project

The goal of this project was to get more comfortable in programming in Python and in writing bigger projects - from planning (e.g. file structure, what kind of classes will it have and how will they interact) to developing using OOP and TDD.

This project helped me practice and understand:

- Unit Testing with [pytest](https://pypi.org/project/pytest/)
- Object-Oriented Programming (encapsulation and abstraction)
- File I/O (reading/writing JSON)
- Parsing command-line arguments with [argparse](https://docs.python.org/3/library/argparse.html)
- Working with third-party libraries (packages)

Additionally, I learned:

- The difference between a module and a package, and what `__init__.py` is used for
- What is [Test Driven Development](NOTES.md#test-driven-development) and how to write code in this way
- More about Git - how to archive, delete, and restore a branch

## Features

### Command-Line Options

```bash
options:
  -h, --help            Show this help message and exit
  -sv, --save SAVE      A JSON file used for storing data.

settings:
  -ht, --height HEIGHT  Board height.
  -wd, --width WIDTH    Board width.
  -sd, --seed SEED      Seed for the random number generator
```

### In-Game Features

- **Welcome Screen** rendered with [pyfiglet](https://pypi.org/project/pyfiglet/)
- **Main Menu** navigation
    - Start game
    - View high-score leaderboard
    - Exit
- **How to Play Screen** - Game rules and controls
- **Game Over Screen** - Shows your final score and saves it in a JSON file
- **High Scores Screen**
- **Keyboard Input** - Move with **W, A, S, D**, quit with **ESC**
- **JSON Repository** - Custom class to handle CRUD operations on save data

## Gameplay

Control a snake in a grid. Eat as many apples as possible without running into your own tail.

- Each apple increases your score by 1
- The snake wraps around screen edges
- The game ends when you collide with yourself
- After the game, your score is saved and shown in the leaderboard.

## File Structure

<details>
<summary>Early version</summary>

```bash
snake/
│
├── snake/
│   ├── __init__.py
│   ├── apple.py
│   ├── game.py
│   └── snake.py
│
├── tests/
│   ├── __init__.py
│   ├── test_apple.py
│   ├── test_game.py
│   └── test_snake.py
│
├── main.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

</details>

<details>

<summary>Final version</summary>

```bash
snake
│
├── .gitignore
├── NOTES.md
├── README.md
│
├── main.py
│
├── requirements.txt
├── saves.json
│
├── snake
│   ├── __init__.py
│   ├── apple.py
│   ├── board.py
│   ├── enums.py
│   ├── game.py
│   ├── player.py
│   ├── renderer.py
│   └── snake.py
│
├── tests
│   ├── __init__.py
│   │
│   ├── data
│   │   ├── empty.json
│   │   ├── invalid.json
│   │   ├── saves.json
│   │   └── valid.json
│   │
│   ├── snake
│   │   ├── __init__.py
│   │   ├── test_apple.py
│   │   ├── test_board.py
│   │   ├── test_game.py
│   │   ├── test_player.py
│   │   ├── test_renderer.py
│   │   └── test_snake.py
│   │
│   └── utils
│       ├── __init__.py
│       ├── test_json_repository.py
│       ├── test_message.py
│       └── test_settings.py
│
└── utils
    ├── __init__.py
    ├── json_repository.py
    ├── message.py
    └── settings.py
```

</details>

## Getting Started

### Installation

1. Clone this repository:
    ```bash
    git clone https://github.com/Matt1479/snake
    cd snake
    ```

2. (Optional) Change Git remote URL to avoid pushing to the original:
    ```bash
    git remote set-url origin <your_repo_url>
    git remote -v # confirm the change
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the project:
```bash
python main.py
```

Add a `-h` or `--help` flag to learn more about usage:
```bash
python main.py --help
```

### Examples

<details>

<summary>Help Screen</summary>

```
$ python main.py --help
usage: Snake [-h] [-sv SAVE] [-ht HEIGHT] [-wd WIDTH] [-sd SEED]

Control a snake in a grid. Try to eat as many apples as possible without crashing into your own tail.

options:
  -h, --help            show this help message and exit
  -sv, --save SAVE      A JSON file used for storing data.

settings:
  -ht, --height HEIGHT  Board's height.
  -wd, --width WIDTH    Board's width.
  -sd, --seed SEED      A number used to initialize a pseudo-random number generator.
```

</details>

<details>

<summary>Welcome Screen</summary>

```
  _____             _        
 / ____|           | |       
| (___  _ __   __ _| | _____ 
 \___ \| '_ \ / _` | |/ / _ \
 ____) | | | | (_| |   <  __/
|_____/|_| |_|\__,_|_|\_\___|


========
Welcome!
========
Press Enter to start...
```

</details>

<details>

<summary>Main Menu</summary>

```
 __  __       _         __  __
|  \/  |     (_)       |  \/  |
| \  / | __ _ _ _ __   | \  / | ___ _ __  _   _
| |\/| |/ _` | | '_ \  | |\/| |/ _ \ '_ \| | | |
| |  | | (_| | | | | | | |  | |  __/ | | | |_| |
|_|  |_|\__,_|_|_| |_| |_|  |_|\___|_| |_|\__,_|


=======
Options
=======
s: Start game
v: View high-score leaderboard
e: Exit
Your choice: 
```

</details>

<details>

<summary>Start Game / How to Play Screen</summary>

```
 _    _                 _          _____  _
| |  | |               | |        |  __ \| |
| |__| | _____      __ | |_ ___   | |__) | | __ _ _   _
|  __  |/ _ \ \ /\ / / | __/ _ \  |  ___/| |/ _` | | | |
| |  | | (_) \ V  V /  | || (_) | | |    | | (_| | |_| |
|_|  |_|\___/ \_/\_/    \__\___/  |_|    |_|\__,_|\__, |
                                                   __/ |
                                                  |___/
Eat as many apples as you can without running into your tail.

Use W, S, A, D to move up, down, left, or right.
Press ESC to exit the game.

Press Enter to start...
```

</details>

<details>

<summary>Gameplay</summary>

<img src="snake.gif">

</details>

<details>

<summary>High-Score Leaderboard Screen</summary>

```
 _    _ _       _        _____
| |  | (_)     | |      / ____|
| |__| |_  __ _| |__   | (___   ___ ___  _ __ ___  ___
|  __  | |/ _` | '_ \   \___ \ / __/ _ \| '__/ _ \/ __|
| |  | | | (_| | | | |  ____) | (_| (_) | | |  __/\__ \
|_|  |_|_|\__, |_| |_| |_____/ \___\___/|_|  \___||___/
           __/ |
          |___/
+------------+------+---------+
| date       |   id |   score |
+============+======+=========+
| 2025-10-31 |    1 |      10 |
+------------+------+---------+
| 2025-10-31 |    0 |       5 |
+------------+------+---------+

Press Enter to return to the main menu
```

</details>

<details>

<summary>Exit Screen</summary>

```
  _____                 _ _                  _ 
 / ____|               | | |                | |
| |  __  ___   ___   __| | |__  _   _  ___  | |
| | |_ |/ _ \ / _ \ / _` | '_ \| | | |/ _ \ | |
| |__| | (_) | (_) | (_| | |_) | |_| |  __/ |_|
 \_____|\___/ \___/ \__,_|_.__/ \__, |\___| (_)
                                 __/ |
                                |___/
Thanks for using Snake!
```

</details>

## Testing

Run all tests:
```bash
pytest tests/
```

## References

The core logic was inspired by this article: [Programming Project: Snake](https://robertheaton.com/2018/12/02/programming-project-5-snake/).
> Note: The article doesn't provide any code - only pseudocode.

Third-party libraries used:
- [easy-getch](https://pypi.org/project/easy-getch/) - Get a single character without pressing enter
- [pyfiglet](https://pypi.org/project/pyfiglet/) - Make large letters out of ordinary text
- [tabulate](https://pypi.org/project/tabulate/) - Pretty-print tabular data
- [pytest](https://pypi.org/project/pytest/) - Testing framework

## License

This project is for educational purposes only and is not licensed for reuse.
