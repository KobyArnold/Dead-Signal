# Dead Signal - MS539 Core Developer Track
# This file tests saving and loading game progress.

import json
import pytest

from pathlib import Path
from player import Player
from item import Item
from world import create_world
from persistence import save_game, load_game


# ==========================================
# NORMAL TEST CASES
# ==========================================


def test_save_game_creates_file(tmp_path: Path) -> None:
    """Verify that saving creates a JSON file."""

    player = Player("Tester")
    world = create_world()

    # Create a temporary file path for testing.
    save_file = tmp_path / "test_save.json"

    save_game(player, world, save_file)

    assert save_file.exists()
    assert save_file.is_file()


def test_save_contains_player_data(tmp_path: Path) -> None:
    """Verify that the save file contains player information."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    save_game(player, world, save_file)

    # Read the JSON file and check the stored information.
    with open(save_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert data["player"]["name"] == "Tester"
    assert data["player"]["health"] == 100
    assert data["player"]["time"] == 60


def test_load_player_resources(tmp_path: Path) -> None:
    """Verify that loading restores the player's resources."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    # Change the starting resources before saving.
    player.take_damage(35)
    player.change_resource("security", 20)
    player.change_resource("time", -15)
    player.change_resource("integrity", 10)

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert loaded_player.name == "Tester"
    assert loaded_player.health == 65
    assert loaded_player.security == 30
    assert loaded_player.time == 45
    assert loaded_player.integrity == 85.5


def test_load_inventory(tmp_path: Path) -> None:
    """Verify that loading restores inventory Item objects."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    # Transfer the medical kit from its locker to the player.
    medkit = world["Storage Room"].remove_item("2")
    player.add_item(medkit)

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert len(loaded_player.inventory) == 1
    assert loaded_player.has_item("Medical Kit")
    assert isinstance(loaded_player.inventory[0], Item)
    assert loaded_player.inventory[0].value == 25

    # Verify that the loaded item still works.
    loaded_player.take_damage(40)

    assert loaded_player.use_medkit() is True
    assert loaded_player.health == 85


def test_load_player_location(tmp_path: Path) -> None:
    """Verify that the player's saved location is restored."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    player.move_to("Storage Room")

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert loaded_player.current_location == "Storage Room"


def test_load_mission_progress(tmp_path: Path) -> None:
    """Verify that completed objectives remain completed."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    player.terminal_restored = True
    player.network_restored = True
    player.integrity = 100

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert loaded_player.terminal_restored is True
    assert loaded_player.network_restored is True
    assert loaded_player.integrity == 100
    assert loaded_player.escaped is False


def test_load_world_progress(tmp_path: Path) -> None:
    """Verify that visited rooms and searched lockers are restored."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    storage = world["Storage Room"]
    storage.visited = True

    # Collect the keycard before saving.
    player.add_item(storage.remove_item("1"))

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)
    loaded_storage = loaded_world["Storage Room"]

    assert loaded_storage.visited is True
    assert "1" not in loaded_storage.items
    assert "2" in loaded_storage.items
    assert "3" in loaded_storage.items
    assert loaded_player.has_item("Level 2 Keycard")


# ==========================================
# BOUNDARY TEST CASES
# ==========================================


def test_save_empty_inventory(tmp_path: Path) -> None:
    """Verify that an empty inventory can be saved and loaded."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert loaded_player.inventory == []


def test_save_zero_health(tmp_path: Path) -> None:
    """Verify that zero health is preserved when loading."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    player.take_damage(100)

    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert loaded_player.health == 0
    assert loaded_player.mission_result().startswith("LOSE")


def test_overwrite_existing_save(tmp_path: Path) -> None:
    """Verify that saving again updates the existing file."""

    player = Player("Tester")
    world = create_world()
    save_file = tmp_path / "test_save.json"

    save_game(player, world, save_file)

    player.take_damage(25)

    # Save again using the same filename.
    save_game(player, world, save_file)

    loaded_player, loaded_world = load_game(save_file)

    assert loaded_player.health == 75


# ==========================================
# INVALID OR FAILURE TEST CASES
# ==========================================


def test_load_missing_file(tmp_path: Path) -> None:
    """Verify that loading a missing file raises an error."""

    save_file = tmp_path / "missing_save.json"

    with pytest.raises(FileNotFoundError):
        load_game(save_file)


def test_load_invalid_json(tmp_path: Path) -> None:
    """Verify that corrupted JSON is rejected."""

    save_file = tmp_path / "invalid_save.json"

    # Create a file that does not contain valid JSON.
    save_file.write_text(
        "This is not valid JSON.",
        encoding="utf-8"
    )

    with pytest.raises(json.JSONDecodeError):
        load_game(save_file)