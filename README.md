# Advent of Code 2026
## What is Advent of Code?
(Advent of Code)[https://adventofcode.com/] is an Advent calendar of small programming puzzles for a variety of skill levels that can be solved in any programming language you like. People use them as interview prep, company training, university coursework, practice problems, a speed contest, or to challenge each other.

## What is the purpose of this repo?
This repo is a personal collection of solutions to the Advent of Code puzzles. It is intended to be a reference for myself and others who are interested in seeing how I solved the puzzles. It is not intended to be a comprehensive guide to solving the puzzles, but rather a collection of my own solutions and explanations. The solutions are written in Python, but the concepts can be applied to any programming language.

## What is included in this repo?
- A folder for each day of the Advent of Code, named in `MM_DD_YY` format. Each folder contains a `README.md` file with the puzzle description and a `puzzle.py` file with my solution to the puzzle.
- A `README.md` file in the root of the repo with an overview of the repo and instructions for how to use it.
- A `puzzle-scaffold` skill that can be used to create a new folder for a puzzle

## What is the technology stack used in this repo?
- Python 3.11
- GitHub Copilot Agents\Skills
- uvicorn   

## How to get started with the puzzle scaffold skill:
1. Install the GitHub Copilot Agents extension in VS Code.
2. Open the command palette (Cmd+Shift+P on Mac, Ctrl+Shift+P on Windows/Linux) and search for "GitHub Copilot Agents: Enable".
3. Once enabled, you can use the puzzle scaffold skill by asking Copilot to scaffold a new puzzle for a given day. For example, you can say "Setup a new puzzle folder for today" or "Setup a new dated puzzle folder for tomorrow" or "Create a puzzle scaffold for 12/03/26". The skill will create a new folder in `MM_DD_YY` format and add a `README.md` file for the puzzle description and a `puzzle.py` file as the starting Python file.

### Run the Puzzle Scaffold

Ask Copilot to scaffold a puzzle for a given day, for example:

- `Setup a new puzzle folder for today`
- `Setup a new dated puzzle folder for tomorrow`
- `Create a puzzle scaffold for 12/03/26`

The `puzzle-scaffold` skill creates a folder in `MM_DD_YY` format and adds:

- `README.md` for the puzzle description
- `puzzle.py` as the starting Python file
