# Dead Signal - JSON Save and Load System
# This file manages saving and loading the player's
# resources, inventory, objectives, and world progress.

import json

from pathlib import Path
from math import isfinite
from player import Player
from item import Item
from location import Location
from world import create_world


def save_game(
    player: Player,
    world: dict[str, Location],
    filename: str | Path = "savegame.json"
) -> None:
    """Save player information and world progress."""

    # Store the player's resources, objectives, and inventory.
    # The information is organized into a JSON-compatible dictionary.
    data = {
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

            # Convert each Item object into a dictionary.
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

    # Remember which locations have been visited
    # and which lockers still contain equipment.
    for name, location in world.items():

        data["world"][name] = {
            "visited": location.visited,
            "remaining_lockers": list(location.items)
        }

    # Write the saved information to a JSON file.
    with open(filename, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            allow_nan=False
        )


def require(condition: bool, message: str) -> None:
    """Reject invalid save data with a readable error message."""

    # This function prevents repeating the same
    # error-handling code throughout the loading process.
    if not condition:

        raise ValueError(f"Invalid save data: {message}")


def load_game(
    filename: str | Path = "savegame.json"
) -> tuple[Player, dict[str, Location]]:
    """Validate saved information and recreate the player and world."""

    # Open and read the existing JSON save file.
    with open(filename, "r", encoding="utf-8") as file:

        data = json.load(file)

    # Make sure the save file contains a dictionary.
    require(
        isinstance(data, dict),
        "expected a JSON object"
    )

    saved = data.get("player")
    saved_world = data.get("world")

    # Make sure both required sections exist.
    require(
        isinstance(saved, dict),
        "missing player information"
    )

    require(
        isinstance(saved_world, dict),
        "missing world information"
    )

    # Validate the player's name.
    name = saved.get("name")

    require(
        isinstance(name, str) and bool(name.strip()),
        "invalid player name"
    )

    # Recreate the player and the original game world.
    player = Player(name)
    world = create_world()

    # Validate each resource before restoring its value.
    for field, maximum in Player.RESOURCE_LIMITS.items():

        value = saved.get(field)

        # Resources must contain valid numbers and remain
        # within their minimum and maximum boundaries.
        require(
            type(value) in (int, float)
            and 0 <= value <= maximum
            and isfinite(value),
            f"invalid {field}"
        )

        setattr(player, field, value)

    # Make sure the player's saved location actually exists.
    location_name = saved.get("current_location")

    require(
        isinstance(location_name, str)
        and location_name in world,
        "unknown player location"
    )

    player.move_to(location_name)

    # Restore the player's mission objectives.
    for field in (
        "terminal_restored",
        "network_restored",
        "escaped"
    ):

        value = saved.get(field)

        # Mission objectives must contain Boolean values.
        require(
            type(value) is bool,
            f"invalid {field}"
        )

        setattr(player, field, value)

    # Prevent mission objectives from being completed
    # in an impossible order.
    require(
        not player.network_restored
        or player.terminal_restored,
        "network restored before terminal"
    )

    require(
        not player.escaped
        or player.network_restored,
        "escape before network restoration"
    )

    # Retrieve and validate the saved inventory.
    inventory = saved.get("inventory")

    require(
        isinstance(inventory, list),
        "invalid inventory"
    )

    # Recreate actual Item objects instead of dictionaries.
    for item in inventory:

        require(
            isinstance(item, dict),
            "invalid inventory item"
        )

        # Make sure the item contains valid text information.
        for field in ("name", "description", "category"):

            require(
                isinstance(item.get(field), str)
                and bool(item[field].strip()),
                f"invalid item {field}"
            )

        # Prevent invalid or negative item values.
        require(
            type(item.get("value")) is int
            and item["value"] >= 0,
            "invalid item value"
        )

        restored_item = Item(
            item["name"],
            item["description"],
            item["category"],
            item["value"]
        )

        # Reject duplicate inventory items.
        require(
            player.add_item(restored_item),
            "duplicate inventory item"
        )

    # Make sure every saved location exists in the game world.
    require(
        set(saved_world) == set(world),
        "missing or unknown locations"
    )

    # Restore each location's saved progress.
    for name, location in world.items():

        saved_location = saved_world[name]

        require(
            isinstance(saved_location, dict),
            "invalid location information"
        )

        visited = saved_location.get("visited")
        lockers = saved_location.get("remaining_lockers")

        # Validate the location's visited status.
        require(
            type(visited) is bool,
            "invalid visited status"
        )

        # Make sure the locker information is a list of strings.
        require(
            isinstance(lockers, list)
            and all(isinstance(x, str) for x in lockers),
            "invalid locker list"
        )

        # Prevent unknown or duplicate locker identifiers.
        require(
            len(lockers) == len(set(lockers))
            and set(lockers) <= set(location.items),
            "unknown or duplicate lockers"
        )

        location.visited = visited

        # Remove items that the player previously collected.
        for locker in list(location.items):

            if locker not in lockers:

                location.remove_item(locker)

    # Return the reconstructed player and game world.
    return player, world