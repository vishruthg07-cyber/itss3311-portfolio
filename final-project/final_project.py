# ITSS 3311 Final Project: Text Adventure Game
# Author: Vishruth Gundkanahalli
# Date: December 8, 2026
# Description: "The Lost Lantern" - a text adventure game where the player
#              wakes up at the edge of the Whispering Woods and makes choices
#              to find a way out. Choices lead to different story paths and
#              seven different endings. The player can go back to a previous
#              choice or restart at any time, and can play again at the end.
 
# ---------- Story data ----------
# STORY: path -> the story text shown when the player reaches that path.
STORY = {
    "start": "You wake up at the edge of the Whispering Woods as the sun sets.\n"
             "An old lantern lies at your feet, flickering faintly.\n"
             "Ahead of you, the trail splits in two.",
    "river": "You follow the sound of water and reach a rushing river.\n"
             "A narrow rope bridge sways above it, and a small wooden boat\n"
             "is tied to the bank.",
    "bridge": "Halfway across the bridge a plank snaps, but you grab the rope\n"
              "and pull yourself to the other side. There, a gray wolf stands\n"
              "guard over a glittering chest.",
    "cabin": "The light comes from a small cabin. An old woman opens the door\n"
             "and smiles. 'You look hungry, traveler. Come in for some soup?'",
    "crossroads": "The old woman points you down the hill to a crossroads.\n"
                  "A wooden sign reads 'Village ->'. A second trail, with no\n"
                  "sign at all, disappears into the dark trees.",
    "dark_woods": "The deeper you go, the brighter the lantern glows. You stop in\n"
                  "front of an ancient oak tree with a small door carved into\n"
                  "its trunk. The lantern hums as if it wants you to go inside.",
    # Ending scenes (the final story text for each ending)
    "ending_waterfall": "You untie the boat and drift downstream. The current gets\n"
                        "faster and faster... until you hear the roar of a waterfall.",
    "ending_wolf": "You raise the lantern and charge at the wolf. It is much\n"
                   "stronger than you, and it chases you all the way back into the woods.",
    "ending_treasure": "You toss the wolf your bread. It eats happily and lies down.\n"
                       "You open the chest and find it full of gold coins!",
    "ending_trapped": "The soup is delicious... and then very sleepy. When you wake up,\n"
                      "the door is locked and the old woman is sharpening a knife.",
    "ending_home": "You follow the sign and reach a friendly village. The villagers\n"
                   "give you a warm meal and a map that leads you home.",
    "ending_guardian": "You step through the door. Inside, the lantern rises into the\n"
                       "air and fills the tree with golden light. A voice says:\n"
                       "'The forest has chosen you as its new guardian.'",
    "ending_lost": "You turn back, but the trail you came from is gone. The lantern\n"
                   "flickers out, and the trees all look the same.",
}
 
CHOICES = {
    "start": [("Take the left path toward the sound of running water.", "river"),
              ("Take the right path toward a faint light.", "cabin"),
              ("Pick up the lantern and walk straight into the dark.", "dark_woods")],
    "river": [("Cross the rope bridge.", "bridge"),
              ("Take the boat downstream.", "ending_waterfall")],
    "bridge": [("Fight the wolf.", "ending_wolf"),
               ("Toss the wolf the bread from your pocket.", "ending_treasure")],
    "cabin": [("Accept the soup.", "ending_trapped"),
              ("Politely say no and ask for directions.", "crossroads")],
    "crossroads": [("Follow the sign to the village.", "ending_home"),
                   ("Take the unmarked trail.", "dark_woods")],
    "dark_woods": [("Open the door in the tree.", "ending_guardian"),
                   ("Turn back the way you came.", "ending_lost")],
}
 
ENDINGS = {
    "ending_waterfall": "Oh no, {name}! You went over the waterfall. GAME OVER.",
    "ending_wolf": "Sorry, {name}. The wolf won this time. GAME OVER.",
    "ending_treasure": "Congratulations, {name}! You found the treasure and completed the game.",
    "ending_trapped": "Yikes, {name}! You are trapped in the witch's cabin. GAME OVER.",
    "ending_home": "Well done, {name}! You made it home safely.",
    "ending_guardian": "Amazing, {name}! You found the SECRET ending and became the Guardian of the Woods.",
    "ending_lost": "Too bad, {name}. You are lost in the Whispering Woods forever. GAME OVER.",
}
 
choices = []
 

 
def get_name():
    """Prompts for and returns the input name."""
    while True:
        name = input("What is your name, adventurer? ").strip()
        if name == "":
            print("Your name can't be empty. Please try again.")
        elif not name.replace(" ", "").isalpha():
            print("Please use letters only for your name.")
        else:
            return name.title()
 
 
def print_welcome(name):
    """Prints the welcome message and rules."""
    print()
    print("=" * 60)
    print(f"Welcome to the Text Adventure Game, {name}!")
    print("THE LOST LANTERN")
    print("=" * 60)
    print("Rules: Make choices to navigate through the story.")
    print(" - Type the NUMBER of a choice and press Enter.")
    print(" - Type B to go back to your previous choice.")
    print(" - Type R to restart the game from the beginning.")
    print(f" - There are {len(ENDINGS)} different endings. Can you find them all?")
    print("=" * 60)
 
 
def get_story(path):
    """Returns the story text for the current path."""
    return STORY.get(path, "Something strange happened... this part of the story is missing.")
 
 
def get_choices(path):
    """Returns the available choices for the current path."""
    return CHOICES.get(path, [])
 
 
def start_game():
    """Initializes the game and presents the first choice."""
    # Reset the game state so every new game starts clean
    choices.clear()
    input("\nPress Enter to start the game...")
    # Show the first scene and get the player's first choice
    return make_choice("start")
 
 
def make_choice(path):
    """Presents the choices for the current path, updates the game state,
    and returns the next path."""
    options = get_choices(path)
 
    # Show the story and the numbered choices
    print()
    print("-" * 60)
    print(get_story(path))
    print()
    for number, (text, next_path) in enumerate(options, start=1):
        print(f"{number}. {text}")
    if choices:
        print("B. Go back to your previous choice.")
    print("R. Restart the game.")
 
    # Keep asking until the player gives a valid answer
    while True:
        answer = input("Enter your choice: ").strip().upper()
 
        # Go back: return to the last path in the history
        if answer == "B":
            if choices:
                previous_path = choices.pop()
                print("You retrace your steps...")
                return previous_path
            print("You are at the very beginning. There is nowhere to go back to.")
            continue
 
        # Restart: clear the history and return to the start
        if answer == "R":
            choices.clear()
            print("Restarting the game from the beginning...")
            return "start"
 
        # Otherwise the answer must be a number
        try:
            number = int(answer)
        except ValueError:
            print(f"'{answer}' is not a valid choice. Enter a number, B, or R.")
            continue
 
        if 1 <= number <= len(options):
            # Save where the player was, then move to the chosen path
            choices.append(path)
            return options[number - 1][1]
        print(f"Please enter a number from 1 to {len(options)}.")
 
 
def play_again():
    """Prompts for and returns 'Y' if the player chooses to play again."""
    while True:
        answer = input("\nWould you like to play again? (Y/N): ").strip().upper()
        if answer in ("Y", "YES"):
            return "Y"
        if answer in ("N", "NO"):
            return "N"
        print("Please enter Y or N.")
 
 
def print_end_message(name, ending):
    """Prints the end message based on the ending achieved."""
    print()
    print("-" * 60)
    print(get_story(ending))
    print()
    print(ENDINGS[ending].format(name=name))
    print(f"You made {len(choices)} decision(s) to get here.")
    print("-" * 60)
 
 
def run_tests():
    """Optional assert tests for get_story and get_choices."""
    assert get_story("start") == STORY["start"]
    assert "missing" in get_story("not_a_real_path")
    assert get_choices("river") == CHOICES["river"]
    assert get_choices("ending_home") == []
    # Every choice must lead to a real story path or ending
    for options in CHOICES.values():
        for text, next_path in options:
            assert next_path in STORY, f"Missing story text for {next_path}"
            assert next_path in CHOICES or next_path in ENDINGS, f"Dead end at {next_path}"
    # There must be at least 3 endings
    assert len(ENDINGS) >= 3
 

 
def main():
    # Get the user's name
    name = get_name()
    # Print the welcome message and rules
    print_welcome(name)
    # Main game loop
    while True:
        # Start the game and get the first path
        current_path = start_game()
        # Keep making choices until the player reaches an ending
        while current_path not in ENDINGS:
            current_path = make_choice(current_path)
        # Print the end message
        print_end_message(name, current_path)
        # Check if the user wants to play again
        replay = play_again()
        if replay != "Y":
            break
    print(f"\nThank you for playing, {name}!")
 
 
if __name__ == "__main__":
    run_tests()
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or closing the input ends the game cleanly instead of crashing
        print("\n\nGame closed. Thanks for playing!")
 