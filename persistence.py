# Dead Signal - JSON save and load system.
import json
from pathlib import Path
from player import Player
from item import Item
from location import Location
from world import create_world


def save_game(player: Player, world: dict[str, Location], filename: str | Path = "savegame.json") -> None:
    """Save player information and world progress."""
    data = {"player": {"name": player.name, "health": player.health,
                       "security": player.security, "time": player.time,
                       "integrity": player.integrity, "current_location": player.current_location,
                       "terminal_restored": player.terminal_restored,
                       "network_restored": player.network_restored, "escaped": player.escaped,
                       "inventory": [{"name": item.name, "description": item.description,
                                      "category": item.category, "value": item.value}
                                     for item in player.inventory]}, "world": {}}
    # Remember which lockers still contain equipment.
    for name, location in world.items():
        data["world"][name] = {"visited": location.visited, "remaining_lockers": list(location.items)}
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_game(filename: str | Path = "savegame.json") -> tuple[Player, dict[str, Location]]:
    """Recreate the player and world from saved information."""
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
    saved = data["player"]
    player = Player(saved["name"])
    for field in ("health", "security", "time", "integrity", "current_location", "terminal_restored", "network_restored", "escaped"):
        setattr(player, field, saved[field])
    # Recreate actual Item objects instead of dictionaries.
    for item in saved["inventory"]:
        player.add_item(Item(item["name"], item["description"], item["category"], item["value"]))
    world = create_world()
    for name, saved_location in data["world"].items():
        location = world[name]
        location.visited = saved_location["visited"]
        for locker in list(location.items):
            if locker not in saved_location["remaining_lockers"]:
                location.remove_item(locker)
    return player, world
