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


# ==========================================
# FINAL CODE REVIEW REGRESSION TESTS
# ==========================================


def test_health_hazard_reports_actual_damage(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that hazards report actual health lost."""

    from hazard import Hazard

    player = Player("Tester")

    # Reduce the player's health to five.
    player.take_damage(95)

    messages: list[str] = []

    # Capture the hazard messages instead of displaying them.
    monkeypatch.setattr(
        "hazard.display_message",
        lambda message, message_type="info": messages.append(message)
    )

    hazard = Hazard(
        "Electrical Sparks",
        "Damaged wiring.",
        "health",
        10
    )

    hazard.apply_effect(player)

    # The player only had five health remaining.
    # The hazard should report five damage instead of ten.
    assert player.health == 0
    assert "Health decreased by 5." in messages
    assert "Health decreased by 10." not in messages


def test_security_hazard_reports_actual_increase(
    monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify that hazards report the actual security increase."""

    from hazard import Hazard

    player = Player("Tester")

    # Increase the player's security alert to 95.
    player.change_resource("security", 85)

    messages: list[str] = []

    # Capture the messages produced by the hazard.
    monkeypatch.setattr(
        "hazard.display_message",
        lambda message, message_type="info": messages.append(message)
    )

    hazard = Hazard(
        "Security Alarm",
        "Motion detected.",
        "security",
        10
    )

    hazard.apply_effect(player)

    # Security cannot increase above 100.
    # The actual increase should only be five.
    assert player.security == 100
    assert "Security alert increased by 5." in messages
    assert "Security alert increased by 10." not in messages
