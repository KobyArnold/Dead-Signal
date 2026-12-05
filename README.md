# Dead Signal

## Project Overview

Dead Signal is a cybersecurity-themed, text-based adventure and
survival game developed using Python for the MS539 Core Developer
Track at the University of Advancing Technology.

The game takes place in the year 2042 inside an underground
research facility. A critical network failure has activated an
emergency lockdown, trapping the player inside the facility.

The player takes on the role of a specialist responsible for
restoring the facility's network and escaping before permanent
lockdown occurs.

Throughout the game, the player must explore locations, collect
items, manage resources, encounter environmental hazards, and
complete mission objectives.

The player's decisions determine whether the mission succeeds
or fails.

---

## Project Information

| Information | Description |
|---|---|
| Project Name | Dead Signal |
| Developer | Koby Arnold |
| University | University of Advancing Technology |
| Course | MS539 |
| Development Track | Core Developer Track |
| Programming Language | Python |
| External Library | Rich |
| Testing Framework | Pytest |
| Data Storage | JSON |
| Version Control | Git and GitHub |
| Project Status | Final Course Submission |

---

## Game Features

- Cybersecurity-themed adventure and survival gameplay.
- Five interconnected locations.
- Interactive terminal-based menus.
- Player health and resource management.
- Time-based survival mechanics.
- Security alert management.
- System integrity management.
- Collectible and usable inventory items.
- Random environmental hazards.
- Location access restrictions.
- Multiple mission objectives.
- Functional winning and losing conditions.
- Persistent save and load functionality.
- Save file validation and exception handling.
- Rich terminal interface integration.
- Object-oriented programming.
- Modular Python project structure.
- 88 automated tests using pytest.

---

## Project Structure

```text
Dead-Signal/
|
|-- tests/
|   |-- test_player.py
|   |-- test_inventory.py
|   |-- test_game_logic.py
|   |-- test_persistence.py
|   |-- test_regression.py
|   |-- test_display.py
|
|-- .gitignore
|-- display.py
|-- events.py
|-- hazard.py
|-- item.py
|-- location.py
|-- main.py
|-- persistence.py
|-- player.py
|-- README.md
|-- requirements.txt
|-- world.py
```

The game automatically creates a `savegame.json` file when the
player saves their progress.

Local saved games, virtual environments, Python cache files,
and temporary testing files are excluded from version control.

---

## Python Module Responsibilities

| File | Description |
|---|---|
| main.py | Controls application startup, the main menu, and the gameplay loop. |
| player.py | Manages player resources, inventory, location, and mission status. |
| world.py | Creates the game world and manages navigation and mission objectives. |
| item.py | Defines collectible inventory items. |
| location.py | Defines locations, exits, items, hazards, and exploration status. |
| hazard.py | Defines environmental hazards and their effects. |
| events.py | Controls random gameplay events. |
| persistence.py | Handles saving, loading, and validating persistent game data. |
| display.py | Manages the terminal interface using Rich. |
| requirements.txt | Documents required Python dependencies. |
| .gitignore | Prevents unnecessary local files from being uploaded to GitHub. |
| README.md | Provides project documentation and instructions. |

---

## Installation Requirements

The following software is required to install and run Dead Signal:

- Python
- Python package installer (pip)
- Rich
- Pytest for automated testing

Git is also recommended for cloning the repository and managing
the project's version history.

The final project was tested using the following environment:

| Software | Version |
|---|---|
| Python | 3.15.2 |
| Rich | 15.0.0 |
| Pytest | 9.2.0 |
| Operating System | Windows |

Other Python versions and operating systems may work, but the
environment listed above was used for final validation.

---

## Installation Instructions

### Step 1: Download the Project

Download or clone the Dead Signal repository from GitHub.

Open the project folder using Visual Studio Code or another
Python-compatible development environment.

Open a terminal inside the project directory.

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents the virtual environment from activating,
the execution policy can temporarily be changed for the current
terminal session.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again.

For macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Verify Dependencies

```powershell
python -m pip check
```

The expected result is:

```text
No broken requirements found.
```

---

## Running the Game

After installing the required dependencies, execute:

```powershell
python main.py
```

The Dead Signal main menu will appear in the terminal.

---

## How to Play

The player's primary objective is to restore the facility's
network and escape before permanent lockdown occurs.

The player must:

1. Explore the research facility.
2. Locate the Level 2 Keycard.
3. Locate the Repair Tools.
4. Manage health, security, and remaining time.
5. Restore the Security Terminal.
6. Restore the facility's network.
7. Escape through the Emergency Exit.

The player can also collect a Medical Kit to restore health
after encountering environmental hazards.

---

## Game Controls

Dead Signal uses numbered terminal menu selections.

Enter the number associated with the desired action and press
Enter.

### Main Menu

| Input | Action |
|---|---|
| 1 | Start a new game |
| 2 | Load a saved game |
| 3 | Exit the application |

### Main Hallway

| Input | Action |
|---|---|
| 1 | Visit the Security Terminal |
| 2 | Visit the Storage Room |
| 3 | Visit the Server Room |
| 4 | Visit the Emergency Exit |
| 5 | View player status |
| 6 | Use a Medical Kit |
| 7 | End exploration |

### Storage Room

| Input | Action |
|---|---|
| 1 | Search Locker 1 |
| 2 | Search Locker 2 |
| 3 | Search Locker 3 |
| 4 | Return to the Main Hallway |

### Saving the Game

When ending exploration during an ongoing mission, the player
will be asked whether they want to save their progress.

| Input | Action |
|---|---|
| y | Save the current game |
| n | Exit without saving |

Invalid menu selections are handled through input validation.
The player will be asked to enter another selection instead
of the application crashing.

---

## Player Resources

The player must manage four primary resources throughout
the game.

| Resource | Initial Value | Maximum Value |
|---|---:|---:|
| Health | 100 | 100 |
| Security Alert | 10 | 100 |
| Time Remaining | 60 | 60 |
| System Integrity | 75.5 | 100 |

### Initial Lockdown Penalty

When starting a new game, the emergency lockdown applies
the following penalties:

- Remaining time decreases by five minutes.
- Security alert level increases by five.

The player's actual starting resources after the initial
lockdown penalty are:

| Resource | Starting Gameplay Value |
|---|---:|
| Health | 100 |
| Security Alert | 15 |
| Time Remaining | 55 |
| System Integrity | 75.5 |

### Health

Health represents the player's physical condition.

Environmental hazards can decrease the player's health.
Medical Kits can restore health.

If health reaches zero, the player loses the mission.

### Security Alert

The security alert level represents how close the facility's
automated security systems are to capturing the player.

Security alarms can increase the security alert level.

If the security alert level reaches 100, the player loses
the mission.

### Time Remaining

Remaining time represents how long the player has before
permanent lockdown occurs.

Exploration, locker searches, and mission objectives consume
time.

If remaining time reaches zero, the player loses the mission.

### System Integrity

System integrity represents the condition of the facility's
network infrastructure.

Restoring the facility's network increases system integrity
to its maximum value.

---

## Game World

Dead Signal contains five connected locations.

```text
                 Security Terminal
                         |
                         |
Storage Room ----- Main Hallway ----- Server Room
                         |
                         |
                  Emergency Exit
```

### Main Hallway

The Main Hallway is the player's starting location and
provides access to the other areas of the facility.

The player can also view their status, use a Medical Kit,
or end exploration from this location.

### Storage Room

The Storage Room contains three lockers with important
equipment and supplies.

The player can collect the Level 2 Keycard, Medical Kit,
and Repair Tools.

Searching lockers may also trigger random environmental
hazards.

### Security Terminal

The Security Terminal controls access to the Server Room.

The player must collect the Level 2 Keycard before restoring
the Security Terminal.

### Server Room

The Server Room contains the facility's damaged network
infrastructure.

The player must restore the Security Terminal and collect
the Repair Tools before restoring the network.

### Emergency Exit

The Emergency Exit allows the player to escape the facility.

The exit remains locked until the facility's network has
been restored.

---

## Time Management

The final gameplay implementation includes time penalties
to make exploration and resource management more meaningful.

| Action | Time Consumed |
|---|---:|
| Initial emergency lockdown | 5 minutes |
| Entering an accessible location | 2 minutes |
| Searching an unopened locker | 5 minutes |
| Restoring the Security Terminal | 10 minutes |
| Restoring the facility network | 10 minutes |
| Returning to the Main Hallway | 0 minutes |
| Viewing player status | 0 minutes |
| Using a Medical Kit | 0 minutes |
| Searching an already opened locker | 0 minutes |

Attempting to enter the locked Server Room does not consume
travel time.

Players must manage their remaining time carefully because
unnecessary exploration can result in permanent lockdown.

---

## Inventory System

The player can collect and use items throughout the game.

| Item | Category | Purpose |
|---|---|---|
| Level 2 Keycard | Access | Allows the Security Terminal to be restored. |
| Medical Kit | Medical | Restores up to 25 health. |
| Repair Tools | Equipment | Allows the facility's network to be restored. |

The inventory system prevents duplicate items from being
collected.

Once an item is collected from a locker, it is removed
from that location.

Medical Kits are removed from the player's inventory after
successful use.

A Medical Kit is not consumed if the player already has
maximum health.

---

## Hazards and Random Events

Random events can occur when the player successfully
searches a locker in the Storage Room.

Each successful locker search has a 50 percent chance of
triggering a hazard.

| Hazard | Effect |
|---|---|
| Electrical Sparks | Decreases health by up to 10. |
| Security Alarm | Increases security alert by up to 10. |

The random event system can also determine that no hazard
occurs.

Hazard notifications display the actual resource change
applied to the player.

Player resources cannot exceed their defined maximum values
or decrease below zero.

---

## Winning the Game

The player wins the game by completing all three mission
objectives:

1. Restore the Security Terminal.
2. Restore the facility's network.
3. Escape through the Emergency Exit.

The winning mission result is:

```text
WIN: You restored the network and escaped!
```

---

## Losing the Game

The player can lose the mission if any of the following
conditions occur:

- Health reaches zero.
- Security alert level reaches 100.
- Remaining time reaches zero.

Possible losing mission results include:

```text
LOSE: Permanent lockdown activated.
```

```text
LOSE: Your health reached zero.
```

```text
LOSE: Automated security captured you.
```

The final gameplay implementation allows permanent lockdown
to occur naturally through unnecessary exploration.

---

## Saving and Loading

Dead Signal uses JSON to provide persistent gameplay.

When the player saves the game, the application creates a
file named:

```text
savegame.json
```

The saved file contains:

- Player name.
- Health.
- Security alert level.
- Remaining time.
- System integrity.
- Current location.
- Inventory items.
- Mission objective progress.
- Previously visited locations.
- Remaining collectible items.

To continue a saved game:

1. Launch Dead Signal.
2. Select Load Game from the main menu.
3. Continue playing from the restored game state.

The game currently supports one save slot.

Saving another game can overwrite the existing save file.

---

## Save File Validation and Exception Handling

The persistence system validates saved game information
before restoring the player's progress.

The application checks for:

- Missing save files.
- Malformed JSON.
- Missing player or world information.
- Invalid resource values.
- Invalid numerical resource types.
- Unknown player locations.
- Invalid mission progression.
- Duplicate inventory items.
- Invalid inventory information.
- Invalid world information.
- Unknown or duplicate locker identifiers.

If a saved game cannot be loaded, the application displays
an error message and exits gracefully.

The validation system improves reliability but is not
designed to prevent deliberate save file modification.

---

## Object-Oriented Programming

Dead Signal uses four primary classes to organize gameplay
information and functionality.

### Player Class

The Player class manages:

- Player name.
- Health.
- Security alert level.
- Remaining time.
- System integrity.
- Inventory.
- Current location.
- Mission objectives.
- Winning and losing conditions.

### Item Class

The Item class represents collectible objects.

Each item contains:

- Name.
- Description.
- Category.
- Value.

### Location Class

The Location class represents areas throughout the facility.

Each location can contain:

- Location name.
- Description.
- Available exits.
- Collectible items.
- Environmental hazards.
- Exploration status.

### Hazard Class

The Hazard class represents environmental threats.

Each hazard contains:

- Name.
- Description.
- Affected resource.
- Severity.

These classes interact throughout the application to provide
organized and reusable gameplay functionality.

---

## External Library Integration

### Rich

Dead Signal uses the Rich Python library to improve the
appearance and readability of the terminal interface.

Rich provides formatted terminal output through components
such as tables, panels, text objects, and console formatting.

Official documentation:

https://rich.readthedocs.io/

### Why Rich Was Selected

Rich was selected because the project is a terminal-based
adventure and survival game.

Standard Python print statements can display gameplay
information, but Rich allows important information to be
presented in a more organized and visually understandable way.

Rich improves the player experience without requiring the
development of a separate graphical user interface.

### Rich Integration Features

The library is used to display:

- Game title.
- Main menu.
- Location menus.
- Player resource bars.
- Inventory tables.
- Mission objective tables.
- Gameplay notifications.
- Warning messages.
- Winning and losing mission results.

### Resource Bar Colors

| Resource | Display Color |
|---|---|
| Health | Green |
| Security Alert | Red |
| Time Remaining | Yellow |
| System Integrity | Cyan |

### Display Functions

| Function | Purpose |
|---|---|
| display_title() | Displays the game title. |
| display_menu() | Displays formatted menu options. |
| create_resource_bar() | Creates resource progress bars. |
| display_status() | Displays player information and resources. |
| display_inventory() | Displays collected inventory items. |
| display_objectives() | Displays mission objective progress. |
| display_message() | Displays formatted gameplay messages. |
| display_mission_result() | Displays the final mission result. |

Rich is documented in requirements.txt and installed with
the other project dependencies.

Twelve automated tests verify the Rich integration.

---

## Automated Testing

Dead Signal uses pytest to verify gameplay functionality,
resource management, persistent data, regression fixes,
and external library integration.

The automated testing suite contains 88 tests across six
testing modules.

### Running All Tests

```powershell
python -m pytest -v
```

For a shorter testing summary:

```powershell
python -m pytest -q
```

### Running Individual Testing Modules

```powershell
python -m pytest tests/test_player.py -v
python -m pytest tests/test_inventory.py -v
python -m pytest tests/test_game_logic.py -v
python -m pytest tests/test_persistence.py -v
python -m pytest tests/test_regression.py -v
python -m pytest tests/test_display.py -v
```

### Automated Testing Breakdown

| Testing Module | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| test_player.py | 18 | 18 | 0 |
| test_inventory.py | 10 | 10 | 0 |
| test_game_logic.py | 24 | 24 | 0 |
| test_persistence.py | 20 | 20 | 0 |
| test_regression.py | 4 | 4 | 0 |
| test_display.py | 12 | 12 | 0 |
| Total | 88 | 88 | 0 |

### Testing Categories

The automated testing suite includes:

- Normal gameplay tests.
- Resource boundary tests.
- Invalid input tests.
- Failure condition tests.
- Inventory tests.
- Mission progression tests.
- Random event tests.
- Persistent data tests.
- Regression tests.
- Rich integration tests.

### Random Event Testing

The random event tests use pytest's monkeypatch functionality
to control random selections.

This allows the tests to verify different random event
outcomes consistently without depending on unpredictable
gameplay results.

### Persistence Testing

Persistence tests use temporary files provided through
pytest's tmp_path functionality.

This prevents automated tests from overwriting the player's
actual saved game.

### Rich Integration Testing

The Rich integration tests use a temporary console and
captured terminal output.

These tests verify formatted menus, resource bars, player
status, inventory, objectives, messages, and mission results.

### Final Automated Testing Results

The final verified automated testing execution produced:

```text
88 passed in 0.29s
```

All 88 automated tests passed with zero outstanding failures.

Execution time may vary depending on the computer used
to run the tests.

---

## Manual Gameplay Validation

Manual testing was completed to verify that the application
functions correctly as a complete game.

| Validation Area | Result |
|---|---|
| Development environment | Passed |
| Game startup | Passed |
| Invalid input handling | Passed |
| Location navigation | Passed |
| Item collection | Passed |
| Medical Kit usage | Passed |
| Random hazards | Passed |
| Rich terminal interface | Passed |
| Winning playthrough | Passed |
| Losing playthrough | Passed |
| Saving gameplay | Passed |
| Loading gameplay | Passed |
| Missing save file handling | Passed |
| Malformed JSON handling | Passed |
| Invalid save data handling | Passed |
| Clean dependency installation | Passed |
| Repository cleanliness | Passed |
| Final automated testing | Passed |

---

## Final Code Review Improvements

A final code review was conducted to identify opportunities
to improve the application before submission.

The following improvements were implemented:

### Gameplay Balance

A two-minute travel penalty was introduced when entering
accessible locations.

This allows unnecessary exploration to naturally result
in permanent lockdown.

### Save File Validation

Additional validation was introduced to prevent invalid
saved game information from being restored.

### Resource Management

Individual maximum values were introduced for player
resources.

Remaining time is now correctly limited to 60 minutes.

Invalid numerical resource changes are also rejected.

### Hazard Notifications

Hazard notifications were updated to report the actual
amount of health lost or security alert increased.

### Terminal Presentation

Duplicated startup output was removed.

The initial player status now reflects the emergency
lockdown penalties.

### Automated Testing Expansion

The automated testing suite was expanded from 56 tests
to 88 tests.

The additional tests verify gameplay balance, resource
boundaries, save file validation, random events, regression
fixes, and Rich integration.

---

## Known Limitations

Although Dead Signal is functional, the current version
contains several limitations.

- The game currently supports one save slot.
- The game world contains five locations.
- The inventory contains three primary item types.
- The game contains two environmental hazard types.
- Mission progression follows a fixed sequence.
- Game world information is defined directly in Python.
- The game uses a terminal interface rather than a GUI.
- Some gameplay modules directly depend on display functions.
- Health and security-based losing conditions are difficult
  to reach during normal gameplay with the current hazards.
- Save validation does not prevent deliberate save editing.

These limitations provide opportunities for future
development.

---

## Future Development

Possible future improvements include:

- Additional locations.
- Additional inventory items.
- Additional environmental hazards.
- Multiple save slots.
- Save timestamps.
- External game world configuration files.
- Additional mission objectives.
- Multiple mission endings.
- Difficulty settings.
- Improved separation of gameplay and presentation.
- Graphical user interface.
- Additional automated testing.

These features are not required for the current Core
Developer Track implementation but could expand the project
in the future.

---

## Development History

Dead Signal was developed throughout the semester using
multiple programming concepts and development milestones.

The project progressed through the following stages:

1. Initial Python adventure game development.
2. Function-based gameplay organization.
3. Modular Python project structure.
4. Object-oriented programming.
5. Persistent save and load functionality.
6. Automated testing with pytest.
7. External library integration using Rich.
8. Final code review.
9. Gameplay and persistence improvements.
10. Expanded automated testing.
11. Final manual gameplay validation.
12. Final project documentation.

Git and GitHub were used throughout development to maintain
version history and document meaningful project changes.

---

## Version Control and Repository Management

The project uses Git for version control.

The .gitignore file prevents unnecessary local files from
being uploaded to GitHub.

Excluded files and directories include:

- Python cache files.
- Python virtual environments.
- Pytest cache files.
- Temporary files.
- Local editor settings.
- Saved game data.
- Environment variable files.
- Testing coverage reports.

Required Python modules, automated tests, dependency
documentation, and project documentation are maintained
within the repository.

---

## Developer

**Koby Arnold**

University of Advancing Technology

MS539 - Core Developer Track

---

## Final Project Status

Dead Signal is a completed Core Developer Track project
that demonstrates:

- Python programming.
- Modular programming.
- Functions.
- Object-oriented programming.
- Persistent data.
- Exception handling.
- Automated testing.
- Regression testing.
- External library integration.
- Version control.
- Code review and documentation.

The final project contains 88 passing automated tests and
has completed manual gameplay validation.

Dead Signal provides a functional foundation for future
cybersecurity-themed game development.