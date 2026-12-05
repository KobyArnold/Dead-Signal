# Dead Signal

## Project Overview

Dead Signal is a Python-based, text-driven survival adventure game that
takes place inside an underground research facility. The player must
explore the facility, collect equipment, restore the network, and escape
before the facility enters permanent lockdown.

This project is being developed for the MS539 Core Developer Track.
Each development checkpoint introduces new programming concepts and
improvements to the game.

## Current Features

- Interactive command-line gameplay.
- Object-oriented programming using Python classes.
- Player health, security, time, and system integrity management.
- Inventory management and usable medical kits.
- Multiple locations and environmental hazards.
- Security terminal and network restoration objectives.
- Winning and losing conditions.
- Input validation and resource boundaries.
- JSON-based game saving and loading.
- Automated testing using pytest.
- Regression testing for identified defects.

## Project Structure

```text
Dead-Signal/
├── main.py
├── player.py
├── item.py
├── world.py
├── location.py
├── hazard.py
├── events.py
├── persistence.py
├── tests/
│   ├── test_player.py
│   ├── test_inventory.py
│   ├── test_game_logic.py
│   ├── test_persistence.py
│   └── test_regression.py
├── .gitignore
└── README.md
```

## File Descriptions

| File | Description |
|---|---|
| main.py | Starts the game and manages the gameplay loop. |
| player.py | Manages player resources, inventory, and mission progress. |
| item.py | Defines collectible and usable items. |
| world.py | Creates the game world and manages gameplay interactions. |
| location.py | Defines locations, exits, items, and hazards. |
| hazard.py | Defines environmental hazards and their effects. |
| events.py | Manages randomized environmental events. |
| persistence.py | Handles saving and loading game progress. |
| tests/ | Contains automated tests. |
| README.md | Contains project documentation. |
| .gitignore | Excludes unnecessary generated files from Git. |

## Requirements

- Python 3.10 or newer.
- pytest.
- A terminal or command prompt.

Install pytest using the following command:

```bash
python -m pip install pytest
```

## Running the Game

Run the following command from the project directory:

```bash
python main.py
```

The player can start a new game, load an existing save, or exit
the application.

## Object-Oriented Design

Dead Signal uses object-oriented programming to separate different
game responsibilities into individual classes.

- Player: Manages player resources, inventory, and mission progress.
- Item: Represents collectible and usable equipment.
- Location: Represents rooms, exits, items, and hazards.
- Hazard: Represents environmental dangers and their effects.

This design makes the project easier to maintain, test, and expand
during future development.

## Testing

Dead Signal uses pytest to perform automated testing. All automated
tests are stored inside a dedicated tests directory.

The purpose of automated testing is to verify that important game
mechanics work correctly and identify defects before additional
features are introduced.

The test suite includes normal, boundary, and invalid input test cases.

### Test Coverage

| Testing File | Number of Tests |
|---|---:|
| test_player.py | 14 |
| test_inventory.py | 10 |
| test_game_logic.py | 18 |
| test_persistence.py | 12 |
| test_regression.py | 2 |
| Total | 56 |

### Player Testing

Player tests verify the following:

- Starting player resources.
- Taking damage.
- Restoring health.
- Maximum and minimum health.
- Changing locations.
- Security alert management.
- Time management.
- System integrity management.
- Invalid resource names.

### Inventory Testing

Inventory tests verify the following:

- Adding items to the inventory.
- Adding multiple items.
- Checking whether an item exists.
- Preventing duplicate items.
- Using medical kits.
- Removing consumed medical kits.
- Preventing health from exceeding 100.
- Attempting to use unavailable items.

### Game Logic Testing

Game logic tests verify the following:

- World creation.
- Valid movement.
- Invalid menu selections.
- Searching storage lockers.
- Unlocking restricted locations.
- Restoring the security terminal.
- Restoring the network.
- Environmental hazards.
- Winning conditions.
- Losing conditions.

### Persistence Testing

Persistence tests verify the following:

- Creating a save file.
- Saving player information.
- Restoring player resources.
- Restoring inventory items.
- Restoring player locations.
- Restoring mission progress.
- Restoring world progress.
- Saving an empty inventory.
- Saving boundary resource values.
- Overwriting an existing save.
- Handling missing save files.
- Handling invalid JSON files.

Temporary files are used during persistence testing to prevent
automated tests from modifying normal game saves.

### Regression Testing

Regression testing is used to verify that previously identified
defects do not return after corrections are implemented.

The regression tests verify that:

- Negative damage values are rejected.
- Negative healing values are rejected.
- Invalid values do not change the player's health.

## Running Automated Tests

### Run All Tests

```bash
python -m pytest -v
```

### Run Player Tests

```bash
python -m pytest tests/test_player.py -v
```

### Run Inventory Tests

```bash
python -m pytest tests/test_inventory.py -v
```

### Run Game Logic Tests

```bash
python -m pytest tests/test_game_logic.py -v
```

### Run Persistence Tests

```bash
python -m pytest tests/test_persistence.py -v
```

### Run Regression Tests

```bash
python -m pytest tests/test_regression.py -v
```

### Expected Testing Results

The completed test suite is designed to contain 56 automated tests.

All tests are expected to pass after the identified defects have
been corrected and all required project files have been implemented.

## Debugging and Defect Correction

Two defects were identified during the review of player resource
management.

### Defect 1: Negative Damage

**Expected Behavior:**

Negative damage should be rejected without changing player health.

**Actual Behavior:**

Negative damage incorrectly increased the player's health.

**Investigation:**

The take_damage method was reviewed to determine how negative
values affected the player's health.

**Root Cause:**

The method did not validate negative damage values before
modifying the player's health.

**Correction:**

Input validation was added to raise a ValueError when a negative
damage value is provided.

**Verification:**

A regression test checks that negative damage is rejected and
the player's health remains unchanged.

### Defect 2: Negative Healing

**Expected Behavior:**

Negative healing should be rejected without changing player health.

**Actual Behavior:**

Negative healing incorrectly decreased the player's health.

**Investigation:**

The restore_health method was reviewed to determine how negative
values affected the player's health.

**Root Cause:**

The method did not validate negative healing values before
modifying the player's health.

**Correction:**

Input validation was added to raise a ValueError when a negative
healing value is provided.

**Verification:**

A regression test checks that negative healing is rejected and
the player's health remains unchanged.

Both regression tests are retained to help prevent these defects
from returning during future development.

## Code Quality Improvements

The following improvements were introduced during this checkpoint:

- Added input validation to damage and healing methods.
- Improved comments and documentation.
- Used descriptive test function names.
- Organized tests into normal, boundary, and invalid categories.
- Used temporary files for persistence testing.
- Maintained separate files for different game responsibilities.
- Used Python type hints and docstrings.
- Added regression tests for identified defects.

## Known Limitations

- The game currently uses a command-line interface.
- The game contains a limited number of locations.
- The number of items and environmental hazards is limited.
- Only one default save file is supported.
- Save files do not have complete data validation.
- Automated tests do not cover every possible gameplay interaction.
- The complete interactive gameplay loop is not automatically tested.
- Some losing conditions are tested by directly modifying player resources.
- Randomized environmental events are not exhaustively tested.
- This checkpoint uses the previous object-oriented submission rather
  than the original function-based assignment.

## Planned Development

- Expand the game world with additional locations.
- Introduce additional items and environmental hazards.
- Improve inventory management.
- Introduce additional gameplay mechanics.
- Support multiple save files.
- Improve save file validation.
- Improve error handling.
- Expand automated test coverage.
- Introduce additional regression tests when defects are discovered.
- Continue improving code quality and documentation.

## Development History

| Checkpoint | Development Focus |
|---|---|
| Checkpoint 1 | Initial project development. |
| Checkpoint 2 | Core gameplay mechanics. |
| Checkpoint 3 | Function-based programming and modular design. |
| Checkpoint 4 | Object-oriented programming. |
| Checkpoint 5 | Automated testing, persistence, debugging, and regression testing. |

## Developer

**Koby Arnold**

University of Advancing Technology

MS539 - Core Developer Track