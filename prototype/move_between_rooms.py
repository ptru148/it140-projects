"""Module Six Milestone starter for the simplified movement prototype."""

# Patrick Trujillo
# IT-140 Module 6 Milestone
# Simplified Text Adventure Game

# Dictionary linking rooms together
rooms = {
    'Attic': {'south': 'Guest Bedroom'},
    'Guest Bedroom': {
        'north': 'Attic',
        'south': 'Foyer'
    },
    'Library': {
        'south': 'Foyer',
        'west': 'Sunroom'
    },
    'Master Bedroom': {
        'south': 'Throne Room'
    },
    'Sunroom': {
        'east': 'Library',
        'south': 'Kitchen'
    },
    'Kitchen': {
        'north': 'Sunroom',
        'south': 'Dungeon',
        'east': 'Foyer'
    },
    'Dungeon': {
        'north': 'Kitchen',
        'east': 'Great Hall'
    },
    'Foyer': {
        'north': 'Library',
        'south': 'Great Hall',
        'west': 'Kitchen',
        'east': 'Throne Room'
    },
    'Great Hall': {
        'north': 'Foyer',
        'south': 'Staff Living Quarters',
        'west': 'Dungeon'
    },
    'Staff Living Quarters': {
        'north': 'Great Hall'
    },
    'Throne Room': {
        'north': 'Master Bedroom',
        'west': 'Foyer'
    }
}

# Starting room
current_room = 'Foyer'

# Game loop
while current_room != 'exit':

    print('\nYou are currently in the', current_room)

    command = input(
        'Enter a direction (north, south, east, west) '
        'or type "exit" to quit: '
    ).lower()

    # Exit game
    if command == 'exit':
        current_room = 'exit'

    # Valid move
    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]

    # Invalid move
    else:
        print('You cannot go that way.')

print('Thanks for playing!')
