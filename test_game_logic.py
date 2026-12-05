# Dead Signal - MS539 Core Developer Track
# This file tests the main gameplay mechanics and mission outcomes.

import pytest

from player import Player
from item import Item
from hazard import Hazard

from world import (
    create_world,
    get_choice,
    hallway,
    search_locker,
    security_terminal,
    server_room,
    emergency_exit,
)


# ==========================================
# NORMAL TEST CASES
# ==========================================


def test_world_creation() -> None:
    """Verify that all five locations are created."""

    world = create_world()

    assert len(world) == 5
    assert "Main Hallway" in world
    assert "Storage Room" in world
    assert "Security Terminal" in world
    assert "Server Room" in world
    assert "Emergency Exit" in world


def test_valid_movement(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify that the player can enter and leave the storage room."""

    player = Player("Tester")
    world = create_world()

    # Select the storage room and then return to the hallway.
    choices = iter(["2", "4"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(choices)
    )

    assert hallway(player, world) is True
    assert world["Storage Room"].visited is True
    assert player.current_location == "Main Hallway"


def test_search_locker(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify that searching a locker awards its item."""

    player = Player("Tester")
    world = create_world()
    storage = world["Storage Room"]

    # Disable random hazards for this test.
    monkeypatch.setattr(
        "world.random_event",
        lambda player, location: None
    )

    search_locker(player, storage, "1")

    assert player.has_item("Level 2 Keycard")
    assert player.time == 55
    assert "1" not in storage.items


def test_restore_security_terminal() -> None:
    """Verify that the keycard allows terminal restoration."""

    player = Player("Tester")
    keycard = Item("Level 2 Keycard", "Unlocks terminal.", "access", 0)

    player.add_item(keycard)
    security_terminal(player)

    assert player.terminal_restored is True
    assert player.time == 50
    assert player.security == 5


def test_restore_network() -> None:
    """Verify that repair tools allow network restoration."""

    player = Player("Tester")
    tools = Item("Repair Tools", "Repairs network.", "equipment", 0)

    player.terminal_restored = True
    player.add_item(tools)

    server_room(player)

    assert player.network_restored is True
    assert player.integrity == 100
    assert player.time == 50


def test_health_hazard() -> None:
    """Verify that an environmental hazard damages the player."""

    player = Player("Tester")
    hazard = Hazard("Electrical Sparks", "Damaged wiring.", "health", 10)

    hazard.apply_effect(player)

    assert player.health == 90


def test_security_hazard() -> None:
    """Verify that a security hazard increases the alert level."""

    player = Player("Tester")
    hazard = Hazard("Security Alarm", "Motion detected.", "security", 10)

    hazard.apply_effect(player)

    assert player.security == 20


def test_complete_winning_mission(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that the player can complete the mission and escape."""

    player = Player("Tester")
    world = create_world()
    storage = world["Storage Room"]

    # Prevent random hazards from affecting the winning route.
    monkeypatch.setattr(
        "world.random_event",
        lambda player, location: None
    )

    # Collect the required equipment.
    search_locker(player, storage, "1")
    search_locker(player, storage, "3")

    # Complete the required mission objectives.
    security_terminal(player)
    server_room(player)
    emergency_exit(player)

    assert player.terminal_restored is True
    assert player.network_restored is True
    assert player.escaped is True
    assert player.mission_result().startswith("WIN")


# ==========================================
# BOUNDARY TEST CASES
# ==========================================


def test_lose_when_health_reaches_zero() -> None:
    """Verify that reaching zero health ends the mission."""

    player = Player("Tester")

    player.take_damage(100)

    assert player.health == 0
    assert player.mission_result().startswith("LOSE")


def test_lose_when_time_reaches_zero() -> None:
    """Verify that running out of time activates lockdown."""

    player = Player("Tester")

    player.change_resource("time", -60)

    assert player.time == 0
    assert player.mission_result().startswith("LOSE")


def test_lose_when_security_reaches_maximum() -> None:
    """Verify that maximum security causes the player to lose."""

    player = Player("Tester")

    player.change_resource("security", 90)

    assert player.security == 100
    assert player.mission_result().startswith("LOSE")


def test_locker_search_during_lockdown(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that items cannot be collected after time expires."""

    player = Player("Tester")
    world = create_world()
    storage = world["Storage Room"]

    monkeypatch.setattr(
        "world.random_event",
        lambda player, location: None
    )

    # Searching a locker requires five minutes.
    player.time = 5

    search_locker(player, storage, "1")

    assert player.time == 0
    assert player.has_item("Level 2 Keycard") is False
    assert "1" in storage.items


# ==========================================
# INVALID OR FAILURE TEST CASES
# ==========================================


def test_invalid_menu_choice(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that invalid menu input is rejected."""

    choices = iter(["invalid", "99", "2"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(choices)
    )

    result = get_choice("Choose: ", ("1", "2"))

    assert result == "2"


def test_terminal_without_keycard() -> None:
    """Verify that the terminal cannot be restored without a keycard."""

    player = Player("Tester")

    security_terminal(player)

    assert player.terminal_restored is False
    assert player.time == 60


def test_locked_server_room(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that the player cannot enter the locked server room."""

    player = Player("Tester")
    world = create_world()

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: "3"
    )

    hallway(player, world)

    assert world["Server Room"].visited is False
    assert player.current_location == "Main Hallway"


def test_network_without_repair_tools() -> None:
    """Verify that the network cannot be repaired without tools."""

    player = Player("Tester")
    player.terminal_restored = True

    server_room(player)

    assert player.network_restored is False
    assert player.integrity == 75.5


def test_escape_before_network_restoration() -> None:
    """Verify that the emergency exit remains locked."""

    player = Player("Tester")

    emergency_exit(player)

    assert player.escaped is False
    assert player.mission_result() == "ONGOING"


def test_search_same_locker_twice(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that a searched locker cannot award another item."""

    player = Player("Tester")
    world = create_world()
    storage = world["Storage Room"]

    monkeypatch.setattr(
        "world.random_event",
        lambda player, location: None
    )

    search_locker(player, storage, "1")
    search_locker(player, storage, "1")

    assert len(player.inventory) == 1
    assert player.time == 55


# ==========================================
# FINAL CODE REVIEW TEST CASES
# ==========================================


def test_travel_consumes_time(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that entering a location consumes two minutes."""

    player = Player("Tester")
    world = create_world()

    # Enter the storage room and return to the hallway.
    choices = iter(["2", "4"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(choices)
    )

    hallway(player, world)

    # Entering the room should consume two minutes.
    # Returning to the hallway should not consume time.
    assert player.time == 58
    assert player.current_location == "Main Hallway"
    assert world["Storage Room"].visited is True


def test_travel_causes_lockdown(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that traveling can cause permanent lockdown."""

    player = Player("Tester")
    world = create_world()

    # Give the player exactly enough time for one trip.
    player.change_resource("time", -58)

    assert player.time == 2

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: "2"
    )

    hallway(player, world)

    # The player should lose before entering the room.
    assert player.time == 0
    assert player.mission_result().startswith("LOSE")
    assert world["Storage Room"].visited is False


def test_natural_losing_mission(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that repeated exploration can naturally end the mission."""

    player = Player("Tester")
    world = create_world()

    # Apply the initial lockdown penalties.
    player.change_resource("time", -5)
    player.change_resource("security", 5)

    # Repeatedly attempt to access the security terminal
    # without collecting the required keycard.
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: "1"
    )

    # Use a limited loop to prevent the test from
    # running forever if the travel penalty stops working.
    for attempt in range(28):

        if player.mission_result() != "ONGOING":

            break

        hallway(player, world)

    # The player should eventually run out of time.
    assert player.time == 0
    assert player.escaped is False
    assert player.mission_result().startswith("LOSE")


def test_random_event_without_hazards(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that locations without hazards do not damage the player."""

    from events import random_event

    player = Player("Tester")
    world = create_world()

    location = world["Main Hallway"]

    # Random selection should not occur in a location
    # that does not contain any hazards.
    def unexpected_choice(options):

        pytest.fail("Random selection should not occur.")

    monkeypatch.setattr(
        "events.random.choice",
        unexpected_choice
    )

    random_event(player, location)

    assert player.health == 100
    assert player.security == 10


def test_random_event_avoids_hazard(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that the player can avoid a random hazard."""

    from events import random_event

    player = Player("Tester")
    world = create_world()

    location = world["Storage Room"]

    # Force the random event to avoid the hazard.
    monkeypatch.setattr(
        "events.random.choice",
        lambda options: True
    )

    random_event(player, location)

    # No resources should have changed.
    assert player.health == 100
    assert player.security == 10


def test_random_event_applies_hazard(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that a selected random hazard affects the player."""

    from events import random_event

    player = Player("Tester")
    world = create_world()

    location = world["Storage Room"]

    # Force the player to encounter the electrical hazard.
    selected_hazard = location.hazards[0]

    choices = iter([
        False,
        selected_hazard
    ])

    monkeypatch.setattr(
        "events.random.choice",
        lambda options: next(choices)
    )

    random_event(player, location)

    # Electrical sparks should cause ten damage.
    assert player.health == 90
    assert player.security == 10
