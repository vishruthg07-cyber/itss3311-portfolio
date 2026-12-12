# Escape the Classroom

## What it does
A text-based escape game. The player moves between three rooms, picks up a flashlight and a key, and has to unlock the exit door before 15 minutes run out. Every action costs time, and the player's score is based on the minutes left.

**Skills:** dictionaries for the room map, lists for inventory, a `while` game loop, if/elif/else, and `try/except` to handle non-number input.

## How to run it
```
python3 escape_classroom.py
```
Winning route: pick up the flashlight, go to the Hallway, go to the Supply Closet, pick up the key, go back to the Hallway, and try the exit door.

## Screenshot
![Escape the Classroom running](screenshot.png)

## Discussion
**Prompt:** *What is a state machine, and where do you see one in everyday software?*

A state machine is a system that moves between different states depending on what choices or actions the user makes. In our text adventure game, the player starts in one room, gets different options, and moves to another room depending on their choice. One real-world example is a customer support chatbot, where the next question depends on the user's previous answer. TurboTax works similarly by asking different questions based on the information someone enters.

## AI and outside code
The program follows the class starter template (the PART 1-6 structure). Claude (AI) helped set up this portfolio repo, write the README, and make the screenshot (the program was run with sample input and its terminal output saved as an image). The Python code is my own class work.
