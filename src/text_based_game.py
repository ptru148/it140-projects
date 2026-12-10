# Patrick Trujillo
# IT-140 Project Two
# Castle Adventure Game

import random


def show_instructions():
    """Display game instructions."""
    print("\n===================================")
    print("       CASTLE ADVENTURE GAME")
    print("===================================")
    print("You are Unther the Valiant.")
    print("Collect all 8 stolen items before")
    print("encountering Gilgamesh the Gruesome.")
    print("\nCommands:")
    print("go north")
    print("go south")
    print("go east")
    print("go west")
    print("go secret")
    print("get <item name>")
    print("===================================")


def show_status(current_room, inventory, rooms):
    """Display player status."""
    print("\n------------------------------")
    print("Current Room:", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])

    print("------------------------------")


def main():

    # Room connections
    rooms = {
        "Foyer": {
            "north": "Library",
            "south": "Great Hall",
            "west": "Kitchen",
            "east": "Throne Room"
        },

        "Library": {
            "south": "Foyer",
            "west": "Sunroom",
            "secret": "Guest Bedroom"
        },

        "Sunroom": {
            "east": "Library",
            "south": "Kitchen",
            "secret": "Attic"
        },

        "Kitchen": {
            "north": "Sunroom",
            "south": "Dungeon",
            "east": "Foyer"
        },

        "Dungeon": {
            "north": "Kitchen",
            "east": "Great Hall",
            "secret": "Staff Living Quarters"
        },

        "Great Hall": {
            "north": "Foyer",
            "south": "Staff Living Quarters",
            "west": "Dungeon"
        },

        "Staff Living Quarters": {
            "north": "Great Hall",
            "secret": "Dungeon"
        },

        "Guest Bedroom": {
            "north": "Attic",
            "south": "Foyer",
            "secret": "Library"
        },

        "Attic": {
            "south": "Guest Bedroom",
            "secret": "Sunroom"
        },

        "Master Bedroom": {
            "south": "Throne Room"
        },

        "Throne Room": {
            "north": "Master Bedroom",
            "west": "Foyer"
        }
    }

    # Collectible items from the storyboard
    items = [
        "Morning Star Mace",
        "Dagger",
        "Shield",
        "Long Sword",
        "Spear",
        "Pitch Fork",
        "Breast Plate",
        "Gauntlets"
    ]

    # Rooms that can contain items or Gilgamesh
    available_rooms = [
        "Library",
        "Sunroom",
        "Kitchen",
        "Dungeon",
        "Great Hall",
        "Staff Living Quarters",
        "Guest Bedroom",
        "Attic",
        "Master Bedroom",
        "Throne Room"
    ]

    # Randomly place Gilgamesh
    villain_room = random.choice(available_rooms)
    rooms[villain_room]["villain"] = "Gilgamesh the Gruesome"

    # Randomly place items
    item_rooms = available_rooms.copy()
    item_rooms.remove(villain_room)
    random.shuffle(item_rooms)

    for i in range(len(items)):
        rooms[item_rooms[i]]["item"] = items[i]

    current_room = "Foyer"
    inventory = []

    show_instructions()

    # Main game loop
    while True:

        show_status(current_room, inventory, rooms)

        # Check if player encounters Gilgamesh
        if "villain" in rooms[current_room]:

            if len(inventory) == len(items):
                print("\nCongratulations!")
                print("You have collected all items and defeated")
                print("Gilgamesh the Gruesome!")
                print("Thanks for playing!")
            else:
                print("\nNOM NOM... GAME OVER!")
                print("Gilgamesh the Gruesome has defeated you.")
                print("Thanks for playing!")

            break

        command = input("Enter your move: ").strip()

        # Handle movement commands
        if command.lower().startswith("go "):

            direction = command[3:].lower()

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]

                if direction == "secret":
                    print("You discovered a secret passage!")
                else:
                    print("You moved", direction + ".")

            else:
                print("You cannot go that way.")

        # Handle item collection
        elif command.lower().startswith("get "):

            requested_item = command[4:]

            if "item" in rooms[current_room]:

                room_item = rooms[current_room]["item"]

                if requested_item.lower() == room_item.lower():

                    inventory.append(room_item)
                    del rooms[current_room]["item"]

                    print(room_item + " added to inventory.")

                    if len(inventory) == len(items):
                        print("\nYou have collected all 8 items!")
                        print("Now find Gilgamesh the Gruesome!")

                else:
                    print("That item is not in this room.")

            else:
                print("There is no item in this room.")

        else:
            print("Invalid command. Please try again.")

    print("\nGame Over.")


main()
