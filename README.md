# Dead Signal

## Project Overview

Dead Signal is a Python-based, text-driven cybersecurity survival
game developed for the MS539 Core Developer Track.

The game takes place in the year 2042 inside an underground research
facility. A network failure has caused an emergency lockdown, trapping
the player inside the facility. The player must explore different
locations, collect equipment, avoid hazards, restore the security
terminal, repair the network, and escape before time runs out.

The project uses object-oriented programming to organize gameplay
mechanics and the Rich Python library to improve the terminal interface.

## Current Features

- Interactive terminal-based gameplay
- Object-oriented programming
- Player health and resource management
- Inventory and item collection
- Multiple explorable locations
- Random events and environmental hazards
- Security terminal restoration
- Network restoration
- Mission objectives
- Win and loss conditions
- Input validation and exception handling
- JSON-based saving and loading
- Color-coded terminal messages
- Formatted menus and inventory tables
- Visual resource progress bars
- Formatted mission completion screens

## Project Structure

```text
Dead-Signal/
│
├── main.py
├── player.py
├── world.py
├── item.py
├── location.py
├── hazard.py
├── events.py
├── persistence.py
├── display.py
├── requirements.txt
├── README.md
└── .gitignore
```

## File Descriptions

| File | Description |
| --- | --- |
| main.py | Controls the main menu, gameplay loop, and mission results. |
| player.py | Manages player resources, inventory, and mission progress. |
| world.py | Controls locations, exploration, and game interactions. |
| item.py | Defines collectible items and their properties. |
| location.py | Defines locations, exits, items, and hazards. |
| hazard.py | Defines hazards and their effects on the player. |
| events.py | Controls randomly occurring events. |
| persistence.py | Handles saving and loading game progress. |
| display.py | Manages the terminal interface using Rich. |
| requirements.txt | Lists the project's external dependencies. |
| .gitignore | Prevents unnecessary local files from being uploaded. |

## Requirements

- Python 3.10 or newer
- Python Package Installer (pip)
- Rich
- Pytest for automated testing
- Git for version control

## Installation

Clone the GitHub repository or download the project files.

Open the project directory in Visual Studio Code.

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
python -m pip install -r requirements.txt
```

If Rich needs to be installed separately, use:

```powershell
python -m pip install rich
```

## Running the Game

Open the terminal inside the project directory and run:

```powershell
python main.py
```

The player will be presented with three options:

1. New Game
2. Load Game
3. Exit Game

## How to Play

The player must explore the research facility while managing health,
security alert levels, remaining time, and system integrity.

To successfully complete the mission, the player must:

1. Explore the storage room.
2. Collect the Level 2 Keycard.
3. Collect the Repair Tools.
4. Restore the security terminal.
5. Enter the server room.
6. Restore the facility network.
7. Escape through the emergency exit.

The player can also collect a Medical Kit to restore lost health.

## Player Resources

| Resource | Starting Value | Description |
| --- | --- | --- |
| Health | 100 | Determines the player's survival. |
| Security Alert | 10 | Represents the facility's security alert level. |
| Time Remaining | 60 minutes | Determines how long the player has to escape. |
| System Integrity | 75.5% | Represents the condition of the facility network. |

Five minutes are removed and the security alert increases by five
when a new game begins.

The player's resources are displayed using colored progress bars
through the Rich library.

## Game Locations

- Main Hallway
- Storage Room
- Security Terminal
- Server Room
- Emergency Exit

Each location provides different interactions that help the player
progress through the mission.

## Inventory System

The player can collect and store items throughout the game.

| Item | Purpose |
| --- | --- |
| Level 2 Keycard | Provides access to the security terminal. |
| Medical Kit | Restores up to 25 health. |
| Repair Tools | Allows the player to restore the facility network. |

The inventory system prevents duplicate items from being collected.
Medical Kits are removed from the inventory after being successfully
used.

## Random Events and Hazards

Searching storage room lockers can trigger random events.

The current hazards include:

- Electrical Sparks: Reduces player health by 10.
- Security Alarm: Increases the security alert level by 10.

Random events make exploration less predictable and require the
player to manage their resources carefully.

## Win and Loss Conditions

### Winning

The player wins by restoring the security terminal, repairing the
facility network, and escaping through the emergency exit.

### Losing

The player loses if any of the following conditions occur:

- Health reaches zero.
- Time remaining reaches zero.
- Security alert reaches 100.

## Saving and Loading

Dead Signal uses JSON to save and load game progress.

When the player voluntarily ends exploration, they are given the
option to save their progress.

The following information is saved:

- Player name
- Health
- Security alert
- Time remaining
- System integrity
- Current location
- Inventory
- Mission objectives
- Visited locations
- Remaining locker items

Saved information is stored in:

```text
savegame.json
```

To continue a saved game, launch the game and select Load Game
from the main menu.

The game includes exception handling for missing or invalid save files.

## Object-Oriented Programming

Dead Signal uses four primary classes to organize the game's logic.

### Player Class

Manages player resources, inventory, movement, and mission progress.

### Item Class

Defines collectible items, descriptions, categories, and values.

### Location Class

Defines explorable locations, available exits, collectible items,
and possible hazards.

### Hazard Class

Defines dangerous events and applies their effects to the player.

Using object-oriented programming makes the project easier to
maintain, expand, debug, and test.

## External Integration

### Rich Python Library

Rich is an external Python library used to improve the appearance
and readability of terminal-based applications.

Official documentation:

https://rich.readthedocs.io/

### Reason for Selecting Rich

I selected Rich because Dead Signal is a terminal-based game.
Although the original game was functional, its interface relied
on basic Python print statements.

Rich allows me to improve the game's presentation without having
to redesign the entire project or create a graphical user interface.

### Integration Features

Rich is used throughout the game to provide:

- Formatted title screens
- Interactive menu presentation
- Colored player resource bars
- Inventory tables
- Mission objective tables
- Color-coded warnings
- Hazard notifications
- Item collection notifications
- Save and load confirmations
- Mission success and failure panels

### Message Colors

| Color | Purpose |
| --- | --- |
| Cyan | General information and navigation |
| Green | Successful actions and completed objectives |
| Yellow | Warnings and incomplete objectives |
| Red | Hazards, errors, and mission failures |

### Display Module

The display.py file was created to separate the game's visual
presentation from its gameplay logic.

The module contains the following functions:

- display_title()
- display_menu()
- create_resource_bar()
- display_status()
- display_inventory()
- display_objectives()
- display_message()
- display_mission_result()

Separating the display functions makes the code easier to maintain
and allows multiple game files to reuse the same formatting functions.

### Impact on Gameplay

The Rich integration improves the player's ability to understand
their current resources, available actions, inventory, and mission
progress.

The integration is intended to preserve the existing gameplay
mechanics while providing a more organized and readable interface.

## Automated Testing

Automated testing was introduced during a previous development
milestone using Pytest.

The previous testing suite contains 56 automated tests covering:

| Testing Category | Number of Tests |
| --- | --- |
| Player Resources | 14 |
| Inventory Management | 10 |
| Game Logic | 18 |
| Persistence | 12 |
| Regression Testing | 2 |
| Total | 56 |

The automated testing files are maintained separately from the
main game branch.

Additional tests will be created to validate the Rich integration.

When the testing files are available in the current branch, run:

```powershell
python -m pytest -v
```

The complete testing suite must be rerun following the external
integration to verify that previous functionality remains intact.

## Debugging and Error Handling

Previous development identified two defects involving negative
damage and negative healing values.

These defects were corrected by validating the supplied values
before modifying the player's health.

Additional error handling includes:

- Invalid menu selections
- Invalid player resource names
- Negative damage values
- Negative healing values
- Duplicate inventory items
- Missing save files
- Invalid JSON save files
- Save and load failures

## Known Limitations

- The game currently uses a terminal-based interface.
- The number of explorable locations is limited.
- The number of collectible items and hazards is limited.
- Only one saved game slot is currently supported.
- Save file validation could be expanded.
- Random events currently use a basic probability system.
- External integration testing is still in progress.

## Future Development

Future improvements may include:

- Additional explorable locations
- Additional items and equipment
- More environmental hazards
- Enemy encounters
- Multiple saved game slots
- Additional mission objectives
- Difficulty settings
- Improved terminal animations
- Additional automated tests
- Expanded gameplay mechanics

## Development History

### Initial Development

- Created the original game concept.
- Implemented basic gameplay and player resources.

### Functional Development

- Organized gameplay into reusable functions.
- Implemented exploration, inventory, and random events.

### Object-Oriented Development

- Introduced the Player, Item, Location, and Hazard classes.
- Improved code organization and maintainability.

### Automated Testing and Persistence

- Introduced Pytest.
- Developed 56 automated tests.
- Corrected player resource defects.
- Implemented JSON-based saving and loading.

### External Integration

- Introduced the Rich Python library.
- Created a separate display module.
- Improved menus and player status displays.
- Added colored progress bars.
- Added formatted inventory and mission objective tables.
- Improved hazard and gameplay notifications.
- Updated external dependency documentation.
- Continued integration testing and validation.

## Developer

Koby Arnold

University of Advancing Technology

MS539 - Core Developer Track

## Project Status

Active Development - External Library Integration