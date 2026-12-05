# Dead Signal - MS539 Core Developer Track
# These regression tests prevent previously identified
# resource management defects from returning.

import pytest

from player import Player


def test_negative_damage() -> None:
    """Verify that negative damage is rejected."""

    player = Player("Tester")

    # Lower the player's health before testing negative damage.
    player.take_damage(40)

    assert player.health == 60

    # Negative damage should not restore health.
    with pytest.raises(ValueError):
        player.take_damage(-20)

    # Health should remain unchanged.
    assert player.health == 60


def test_negative_healing() -> None:
    """Verify that negative healing is rejected."""

    player = Player("Tester")

    player.take_damage(40)

    assert player.health == 60

    # Negative healing should not damage the player.
    with pytest.raises(ValueError):
        player.restore_health(-20)

    assert player.health == 60