# Dead Signal

MS539 — Checkpoint 4 — Core Developer Track

## Project Overview

Dead Signal is a Python command-line survival game that takes place in an underground research facility in the year 2042. The player must restore the facility's network and escape before the emergency lockdown is completed.

## Object Model

### Player

The Player class represents the player character and manages health, security alerts, remaining time, system integrity, inventory, location, and mission progress.

### Item

The Item class represents collectible equipment. Each item has a name, description, category, and value. The current items include the Level 2 Keycard, Medical Kit, and Repair Tools.

### Hazard

The Hazard class represents dangerous events that affect the player. Electrical Sparks decrease the player's health, while Security Alarms increase the security alert.

### Location

The Location class represents the different areas of the facility. Each location contains a name, description, available exits, items, hazards, and visited status.

## Constructors and Self

Each class uses the `__init__()` constructor to create its starting attributes. I used `self` to access the attributes and methods belonging to each object.

## Encapsulation

I moved functions that manage player information into the Player class. This allows the player object to manage its own health, inventory, resources, and mission progress.

## Composition

The Player object contains Item objects in its inventory. Location objects also contain Item and Hazard objects.

When the player searches a locker, an Item object is transferred from the Location object to the Player object's inventory.

Hazard objects interact with the Player object by changing its health or security alert.

## Inheritance

I decided not to use inheritance because it is not required for the Core Developer Track and would add unnecessary complexity to the current game.

## Functions and Methods

Several functions from Checkpoint 3 were moved into the Player class. General functions such as input validation, random event selection, and menu navigation remain outside the classes.

## Project Structure

- `main.py` — Starts and controls the game.
- `player.py` — Contains the Player class.
- `item.py` — Contains the Item class.
- `hazard.py` — Contains the Hazard class.
- `location.py` — Contains the Location class.
- `events.py` — Handles random events.
- `world.py` — Creates the world and handles gameplay.
- `README.md` — Contains project documentation.

## Current Features

- Command-line gameplay
- Multiple locations
- Player choices and navigation
- Object-based inventory
- Health and resource management
- Random hazards
- Win and lose conditions
- Input validation
- Modular Python files
- Type hints and docstrings
- Object-oriented programming

## How to Run

Open the project folder in Visual Studio Code and enter `python main.py` in the terminal.

Python 3.9 or later is required.

## Win Conditions

The player must collect the required equipment, restore the security terminal, restore the main network, and reach the emergency exit.

## Lose Conditions

The player loses if health reaches zero, remaining time reaches zero, or the security alert reaches 100.

## Known Limitations

The game currently runs through the command line. Random hazards only occur when searching storage lockers. The player cannot currently save or load their progress.

## Planned Development

In the next checkpoint, I plan to add a system that allows the player to save and load their progress.

## Checkpoint 4 Summary

For this checkpoint, I converted Dead Signal into an object-oriented program using four classes. These changes helped me understand how objects can store information, perform actions, and interact with one another while preserving the functionality from previous checkpoints.