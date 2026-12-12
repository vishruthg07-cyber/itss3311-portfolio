# The Lost Lantern (Final Project)

## What it does
A choose-your-own-adventure text game. The player wakes up at the edge of the Whispering Woods and makes choices that lead down different story paths to one of 7 endings, including a secret one. The story text and choices are stored in dictionaries and looked up by path, so the content is kept separate from the game logic. The player can type **B** to go back to their previous choice, **R** to restart, and can play again at the end.

**Skills:** dictionaries as story data, functions (one per job: name, welcome, choices, endings, play again), while loops, input validation with `try`/`except`, a list that tracks choice history for going back, and `assert` tests that check every choice leads to a real scene or ending.

## How to run it
```
python3 final_project.py
```
Type your name, press Enter to start, then type the number of a choice. Type `B` to go back or `R` to restart.

## Screenshots
**Name validation and welcome:** a name with numbers is rejected before the game starts.

![Name check and welcome screen](screenshot_start.png)

**Choices, an invalid number, and going back:** `9` is rejected, and `B` returns to the previous scene.

![Making choices and going back](screenshot_choices.png)

**The secret ending:** the game counts the decisions made and offers to play again.

![Secret ending](screenshot_ending.png)

## Discussion
_TODO: 3-4 sentences in my own words answering this project's Career Map discussion prompt, tied to its real-world parallel._

## AI and outside code
Claude (AI) helped set up this portfolio folder and write this README. The screenshots are from my own runs of the program. The Python code is my own class work.
