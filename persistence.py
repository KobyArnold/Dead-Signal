# Dead Signal - MS539 Core Developer Track
# This file handles saving and loading game progress.

import json

from pathlib import Path
from player import Player
from item import Item
from location import Location
from world import create_world


def save_game(
    player: Player,
    world: dict[str, Location],
    filename: str | Path = "savegame.json"
) -> None:
    """Save the player's information and world progress to a JSON file."""

    # Store the player's current information.
    save_data = {
        "player": {
            "name": player.name,
            "health": player.health,
            "security": player.security,
            "time": player.time,
            "integrity": player.integrity,
            "current_location": player.current_location,
            "terminal_restored": player.terminal_restored,
            "network_restored": player.network_restored,
            "escaped": player.escaped,
            "inventory": [
                {
                    "name": item.name,
                    "description": item.description,
                    "category": item.category,
                    "value": item.value
                }
                for item in player.inventory
            ]
        },
        "world": {}
    }

    # Store which locations have been visited and which
    # lockers still contain equipment.
    for name, location in world.items():
        save_data["world"][name] = {
            "visited": location.visited,
            "remaining_lockers": list(location.items.keys())
        }

    # Write the game information to a JSON file.
    with open(filename, "w", encoding="utf-8") as save_file:
        json.dump(save_data, save_file, indent=4)


def load_game(
    filename: str | Path = "savegame.json"
) -> tuple[Player, dict[str, Location]]:
    """Load saved information and recreate the player and world."""

    # Read the saved JSON information.
    with open(filename, "r", encoding="utf-8") as save_file:
        save_data = json.load(save_file)

    player_data = save_data["player"]

    # Create a player using the saved name.
    player = Player(player_data["name"])

    # Restore the player's saved resources.
    player.health = player_data["health"]
    player.security = player_data["security"]
    player.time = player_data["time"]
    player.integrity = player_data["integrity"]

    # Restore location and mission progress.
    player.current_location = player_data["current_location"]
    player.terminal_restored = player_data["terminal_restored"]
    player.network_restored = player_data["network_restored"]
    player.escaped = player_data["escaped"]

    # Recreate the Item objects from the saved inventory.
    for item_data in player_data["inventory"]:
        item = Item(
            item_data["name"],
            item_data["description"],
            item_data["category"],
            item_data["value"]
        )

        player.add_item(item)

    # Recreate the original game world.
    world = create_world()

    # Restore the saved world progress.
    for name, location_data in save_data["world"].items():
        location = world[name]

        location.visited = location_data["visited"]
        remaining_lockers = location_data["remaining_lockers"]

        # Remove equipment that was already collected.
        # This prevents collected items from respawning.
        for locker in list(location.items.keys()):
            if locker not in remaining_lockers:
                location.remove_item(locker)

    return player, world