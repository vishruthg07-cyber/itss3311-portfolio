# Test and Debug Challenge

## What it does
A set of 15 broken Python snippets that I fixed, sorted into three levels: syntax errors (code that will not run), runtime errors (code that crashes), and logic errors (code that runs but gives the wrong answer). Each fix has a comment explaining what was wrong.

**Skills:** reading tracebacks, fixing syntax/runtime/logic errors, type conversion, `try/except FileNotFoundError`, and stopping an infinite loop.

## How to run it
```
python3 test_and_debug.py
```
It runs from top to bottom and prints each fixed result.

## Screenshot
![Test and debug running](screenshot.png)

## Discussion
**Prompt:** *Why are logic errors harder to find than syntax errors?*

Logic errors are harder to find than syntax errors because the program can run without showing any error messages, even when the results are wrong. Syntax errors usually stop the program immediately, making them easier to identify. During the Test & Debug activity, I fixed a logic error where the program ran but produced an incorrect result, and I used print statements and checked the code line by line to find and correct the mistake. In real companies, on-call engineers and code reviewers have to carefully test programs and review the code to catch these types of mistakes before they affect users.

## AI and outside code
The broken problems were provided by the instructor; the fixes and comments are mine. Claude (AI) helped set up this portfolio repo, write the README, and make the screenshot (the program was run with sample input and its terminal output saved as an image). The Python code is my own class work.
