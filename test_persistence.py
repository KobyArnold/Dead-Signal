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


# ==========================================
# FINAL CODE REVIEW TEST CASES
# ==========================================


def create_test_save(tmp_path: Path) -> Path:
    """Create a valid save file for validation testing."""

    player = Player("Tester")
    world = create_world()

    save_file = tmp_path / "validation_save.json"

    save_game(player, world, save_file)

    return save_file


def test_load_missing_player_data(tmp_path: Path) -> None:
    """Verify that a save without player information is rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # Remove the required player section.
    del data["player"]

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="missing player"):

        load_game(save_file)


def test_load_invalid_health(tmp_path: Path) -> None:
    """Verify that negative saved health is rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # Give the saved player an invalid health value.
    data["player"]["health"] = -25

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="invalid health"):

        load_game(save_file)


def test_load_invalid_time(tmp_path: Path) -> None:
    """Verify that saved time cannot exceed 60 minutes."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # Attempt to load more time than the game allows.
    data["player"]["time"] = 100

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="invalid time"):

        load_game(save_file)


def test_load_invalid_resource_type(tmp_path: Path) -> None:
    """Verify that resources containing text are rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # Resources should contain numbers instead of strings.
    data["player"]["security"] = "high"

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="invalid security"):

        load_game(save_file)


def test_load_unknown_location(tmp_path: Path) -> None:
    """Verify that an unknown player location is rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # This location does not exist in the game world.
    data["player"]["current_location"] = "Unknown Room"

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="unknown player location"):

        load_game(save_file)


def test_load_invalid_mission_order(tmp_path: Path) -> None:
    """Verify that impossible mission progress is rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # The network cannot be restored before the terminal.
    data["player"]["terminal_restored"] = False
    data["player"]["network_restored"] = True

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="network restored before terminal"):

        load_game(save_file)


def test_load_duplicate_inventory(tmp_path: Path) -> None:
    """Verify that duplicate saved inventory items are rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    item = {
        "name": "Medical Kit",
        "description": "Restores up to 25 health.",
        "category": "medical",
        "value": 25
    }

    # Add the same item to the inventory twice.
    data["player"]["inventory"] = [
        item,
        item.copy()
    ]

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="duplicate inventory item"):

        load_game(save_file)


def test_load_invalid_locker(tmp_path: Path) -> None:
    """Verify that unknown locker identifiers are rejected."""

    save_file = create_test_save(tmp_path)

    data = json.loads(
        save_file.read_text(encoding="utf-8")
    )

    # Locker 99 does not exist in the storage room.
    data["world"]["Storage Room"]["remaining_lockers"].append("99")

    save_file.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="unknown or duplicate lockers"):

        load_game(save_file)
