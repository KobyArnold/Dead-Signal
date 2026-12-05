# Dead Signal - MS539 Core Developer Track
# This file tests the player's inventory and item usage.

from player import Player
from item import Item


# ==========================================
# NORMAL TEST CASES
# ==========================================


def test_add_item() -> None:
    """Verify that an item can be added to the inventory."""

    player = Player("Tester")
    item = Item("Level 2 Keycard", "Unlocks doors.", "access", 0)

    assert player.add_item(item) is True
    assert item in player.inventory
    assert len(player.inventory) == 1


def test_has_item() -> None:
    """Verify that the player can locate an owned item."""

    player = Player("Tester")
    item = Item("Repair Tools", "Repairs the network.", "equipment", 0)

    player.add_item(item)

    assert player.has_item("Repair Tools") is True


def test_add_multiple_items() -> None:
    """Verify that the inventory can hold multiple items."""

    player = Player("Tester")

    keycard = Item("Level 2 Keycard", "Unlocks doors.", "access", 0)
    tools = Item("Repair Tools", "Repairs the network.", "equipment", 0)

    player.add_item(keycard)
    player.add_item(tools)

    assert len(player.inventory) == 2
    assert player.has_item("Level 2 Keycard") is True
    assert player.has_item("Repair Tools") is True


def test_use_medkit() -> None:
    """Verify that using a medical kit restores health."""

    player = Player("Tester")
    medkit = Item("Medical Kit", "Restores health.", "medical", 25)

    # Damage the player before using the medical kit.
    player.take_damage(40)
    player.add_item(medkit)

    assert player.health == 60
    assert player.use_medkit() is True
    assert player.health == 85


def test_medkit_removed_after_use() -> None:
    """Verify that a medical kit is removed after being used."""

    player = Player("Tester")
    medkit = Item("Medical Kit", "Restores health.", "medical", 25)

    player.take_damage(30)
    player.add_item(medkit)
    player.use_medkit()

    assert player.has_item("Medical Kit") is False
    assert len(player.inventory) == 0


# ==========================================
# BOUNDARY TEST CASES
# ==========================================


def test_medkit_near_maximum_health() -> None:
    """Verify that a medical kit cannot increase health above 100."""

    player = Player("Tester")
    medkit = Item("Medical Kit", "Restores health.", "medical", 25)

    player.take_damage(5)
    player.add_item(medkit)

    assert player.use_medkit() is True
    assert player.health == 100


def test_medkit_at_full_health() -> None:
    """Verify that a medical kit is not wasted at full health."""

    player = Player("Tester")
    medkit = Item("Medical Kit", "Restores health.", "medical", 25)

    player.add_item(medkit)

    assert player.use_medkit() is False
    assert player.health == 100
    assert player.has_item("Medical Kit") is True


# ==========================================
# INVALID OR FAILURE TEST CASES
# ==========================================


def test_duplicate_item() -> None:
    """Verify that duplicate items cannot be added."""

    player = Player("Tester")
    keycard = Item("Level 2 Keycard", "Unlocks doors.", "access", 0)

    assert player.add_item(keycard) is True
    assert player.add_item(keycard) is False
    assert len(player.inventory) == 1


def test_nonexistent_item() -> None:
    """Verify that an unavailable item cannot be found."""

    player = Player("Tester")

    assert player.has_item("Repair Tools") is False


def test_use_unavailable_medkit() -> None:
    """Verify that the player cannot use a medical kit they do not own."""

    player = Player("Tester")

    player.take_damage(40)

    assert player.use_medkit() is False
    assert player.health == 60
    assert len(player.inventory) == 0