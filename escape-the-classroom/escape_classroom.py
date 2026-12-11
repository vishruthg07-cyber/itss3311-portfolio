# ============================================================
# ITSS 3311 - Escape the Classroom
# Student Name: Vishruth Gundkanahalli
# ============================================================
 
# ---------- PART 1: Welcome the Player ----------
name = input("Enter your name: ")
 
print(f"Welcome to Escape the Classroom, {name}!")
print("The door is locked and the bell rings soon.")
print("Find the key and escape before time runs out.")
print()
 
# ---------- PART 2: Map and Starting Variables ----------
descriptions = {
    "Classroom": "Empty desks and a whiteboard.",
    "Hallway": "A long hallway. The exit door is locked.",
    "Supply Closet": "Shelves full of old supplies."
}
 
exits = {
    "Classroom": ["Hallway"],
    "Hallway": ["Classroom", "Supply Closet"],
    "Supply Closet": ["Hallway"]
}
 
items = {
    "Classroom": "flashlight",
    "Hallway": "",
    "Supply Closet": "key"
}
 
location = "Classroom"
inventory = []
minutes_left = 15
escaped = "N"
quit_game = "N"
 
print(f"You are in the {location}.")
print(descriptions[location])
print(f"You have {minutes_left} minutes.")
print()
 
# ---------- PART 3: Game Loop ----------
while escaped == "N" and minutes_left > 0 and quit_game != "Y":
    print(f"Location: {location}  |  Minutes left: {minutes_left}")
    print("What do you want to do?")
    print("1. Look around")
    print("2. Pick something up")
    print("3. Go to another room")
    print("4. Check inventory")
    print("5. Try the exit door")
    print("6. Give up")
 
    choice = input("Enter your choice (1-6): ")
    print()
 
    # ---------- PART 4: Look Around and Pick Up ----------
    if choice == "1":
        minutes_left = minutes_left - 1
        if location == "Supply Closet" and "flashlight" not in inventory:
            print("It is pitch dark in here. You need a light.")
        else:
            print(descriptions[location])
            if items[location] != "" and items[location] not in inventory:
                print(f"You see a {items[location]}.")
 
    elif choice == "2":
        minutes_left = minutes_left - 1
        item = items[location]
        if location == "Supply Closet" and "flashlight" not in inventory:
            print("It is too dark to find anything.")
        elif item == "" or item in inventory:
            print("There is nothing to pick up here.")
        else:
            inventory.append(item)
            print(f"You picked up the {item}.")
 
    # ---------- PART 5: Move, Inventory, Exit, Give Up ----------
    elif choice == "3":
        minutes_left = minutes_left - 1
        print("Where to?")
        number = 1
        for room in exits[location]:
            print(f"{number}. {room}")
            number = number + 1
        dest = input("Enter your choice: ")
        try:
            dest_number = int(dest)
            if 1 <= dest_number <= len(exits[location]):
                location = exits[location][dest_number - 1]
                print(f"You walk to the {location}.")
            else:
                print("There is no room with that number.")
        except ValueError:
            print("Please enter a number.")
 
    elif choice == "4":
        if len(inventory) == 0:
            print("You are carrying nothing.")
        else:
            print(f"You are carrying: {inventory}")
 
    elif choice == "5":
        minutes_left = minutes_left - 1
        if location != "Hallway":
            print("There is no exit door here.")
        elif "key" in inventory:
            escaped = "Y"
            print("The key turns. The door swings open!")
        else:
            print("The door is locked. You need a key.")
 
    elif choice == "6":
        quit_game = "Y"
        print("You sat down and gave up.")
 
    else:
        print("Invalid choice. Try again.")
 
    print()
 
# ---------- PART 6: End of Game ----------
print("----- End of Game -----")
if escaped == "Y":
    print("*****************")
    print("* YOU ESCAPED!  *")
    print("*****************")
    print(f"You finished with {minutes_left} minutes left.")
    print(f"Your score is: {minutes_left * 10}")
elif minutes_left <= 0:
    print("The bell rang. You are stuck at school.")
elif quit_game == "Y":
    print("You gave up. The bell is still ringing.")
 
print()
print(f"Thanks for playing, {name}!")
 
