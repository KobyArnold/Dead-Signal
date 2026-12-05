
# Dead Signal - MS539 Core Developer Track
# This file tests the behavior of the Player class.
# Each test creates a new player so the tests do not
# interfere with one another.

import pytest

from player import Player


# ==========================================
# NORMAL TEST CASES
# ==========================================


def test_starting_resources() -> None:
    """Verify that a new player has the correct starting resources."""

    # Create a new player for testing.
    player = Player("Tester")

    # Check the player's starting information.
    assert player.name == "Tester"
    assert player.health == 100
    assert player.security == 10
    assert player.time == 60
    assert player.integrity == 75.5


def test_player_takes_damage() -> None:
    """Verify that taking damage decreases player health."""

    player = Player("Tester")

    # Apply 20 damage to the player.
    player.take_damage(20)

    # The player should have 80 health remaining.
    assert player.health == 80


def test_player_restores_health() -> None:
    """Verify that restoring health increases player health."""

    player = Player("Tester")

    # Damage the player before restoring health.
    player.take_damage(40)

    # Restore 25 health.
    player.restore_health(25)

    assert player.health == 85


def test_player_changes_location() -> None:
    """Verify that the player's current location can be changed."""

    player = Player("Tester")

    # Move the player into the storage room.
    player.move_to("Storage Room")

    assert player.current_location == "Storage Room"


def test_security_increases() -> None:
    """Verify that the security alert increases correctly."""

    player = Player("Tester")

    player.change_resource("security", 15)

    assert player.security == 25


def test_time_decreases() -> None:
    """Verify that the remaining time decreases correctly."""

    player = Player("Tester")

    player.change_resource("time", -10)

    assert player.time == 50


def test_integrity_increases() -> None:
    """Verify that system integrity can be restored."""

    player = Player("Tester")

    player.change_resource("integrity", 24.5)

    assert player.integrity == 100


# ==========================================
# BOUNDARY TEST CASES
# ==========================================


def test_maximum_health() -> None:
    """Verify that health cannot exceed 100."""

    player = Player("Tester")

    # Attempt to restore health above the maximum.
    player.restore_health(50)

    assert player.health == 100


def test_minimum_health() -> None:
    """Verify that health cannot fall below zero."""

    player = Player("Tester")

    # Apply more damage than the player has health.
    player.take_damage(150)

    assert player.health == 0


def test_health_reaches_exactly_zero() -> None:
    """Verify that health can reach exactly zero."""

    player = Player("Tester")

    player.take_damage(100)

    assert player.health == 0


def test_minimum_time() -> None:
    """Verify that remaining time cannot become negative."""

    player = Player("Tester")

    player.change_resource("time", -100)

    assert player.time == 0


def test_maximum_security() -> None:
    """Verify that the security alert cannot exceed 100."""

    player = Player("Tester")

    player.change_resource("security", 150)

    assert player.security == 100


def test_maximum_integrity() -> None:
    """Verify that system integrity cannot exceed 100."""

    player = Player("Tester")

    player.change_resource("integrity", 50)

    assert player.integrity == 100


# ==========================================
# INVALID OR FAILURE TEST CASES
# ==========================================


def test_invalid_resource() -> None:
    """Verify that an invalid resource raises a ValueError."""

    player = Player("Tester")

    # Stamina is not a resource in Dead Signal.
    # The function should reject the invalid resource.
    with pytest.raises(ValueError):

        player.change_resource("stamina", 20)


# ==========================================
# FINAL CODE REVIEW TEST CASES
# ==========================================


def test_maximum_time() -> None:
    """Verify that time cannot increase above 60 minutes."""

    player = Player("Tester")

    # Attempt to increase time above its maximum.
    player.change_resource("time", 50)

    # Time should remain at its maximum of 60.
    assert player.time == 60


def test_restore_time_to_maximum() -> None:
    """Verify that time can be restored without exceeding 60."""

    player = Player("Tester")

    # Reduce the player's remaining time.
    player.change_resource("time", -30)

    assert player.time == 30

    # Attempt to restore more time than the player lost.
    player.change_resource("time", 100)

    assert player.time == 60


def test_reject_infinite_resource_change() -> None:
    """Verify that infinite resource changes are rejected."""

    player = Player("Tester")

    # Attempt to apply an infinite resource change.
    with pytest.raises(ValueError):

        player.change_resource("health", float("inf"))

    # The player's health should remain unchanged.
    assert player.health == 100


def test_reject_nan_resource_change() -> None:
    """Verify that invalid numerical resource changes are rejected."""

    player = Player("Tester")

    # NaN stands for Not a Number.
    # It should not be accepted as a resource change.
    with pytest.raises(ValueError):

        player.change_resource("time", float("nan"))

    assert player.time == 60
