# Dead Signal - MS539 Core Developer Track
# This file tests the Rich external library integration.
# These tests verify that menus, resource bars, inventory,
# objectives, and mission results display correctly.

import pytest

from io import StringIO

from rich.console import Console
from rich.text import Text

from player import Player
from item import Item

from display import (
    display_title,
    display_menu,
    create_resource_bar,
    display_status,
    display_inventory,
    display_objectives,
    display_message,
    display_mission_result
)


@pytest.fixture
def captured_console(
    monkeypatch: pytest.MonkeyPatch
) -> StringIO:
    """Create a temporary console for testing Rich output."""

    # StringIO allows the test to capture text in memory
    # instead of displaying it in the actual terminal.
    output = StringIO()

    test_console = Console(
        file=output,
        force_terminal=False,
        color_system=None,
        width=120
    )

    # Replace the game's console with the testing console.
    monkeypatch.setattr(
        "display.console",
        test_console
    )

    return output


# ==========================================
# NORMAL TEST CASES
# ==========================================


def test_display_title(
    captured_console: StringIO
) -> None:
    """Verify that the game title and lockdown message appear."""

    display_title()

    output = captured_console.getvalue()

    assert "D E A D  S I G N A L" in output
    assert "EMERGENCY LOCKDOWN ACTIVE" in output


def test_display_menu(
    captured_console: StringIO
) -> None:
    """Verify that menu options are displayed correctly."""

    options = {
        "1": "New Game",
        "2": "Load Game",
        "3": "Exit Game"
    }

    display_menu("Main Menu", options)

    output = captured_console.getvalue()

    assert "Main Menu" in output
    assert "New Game" in output
    assert "Load Game" in output
    assert "Exit Game" in output


def test_resource_bar_half_full() -> None:
    """Verify that a half-full resource bar is created correctly."""

    bar = create_resource_bar(
        50,
        100,
        "green"
    )

    # The function should return a Rich Text object.
    assert isinstance(bar, Text)

    # Half of the twenty sections should be filled.
    assert bar.plain.count("\u2588") == 10
    assert bar.plain.count("\u2591") == 10

    assert "50/100" in bar.plain


def test_display_player_status(
    captured_console: StringIO
) -> None:
    """Verify that the player's resources are displayed."""

    player = Player("Tester")

    display_status(player)

    output = captured_console.getvalue()

    assert "Tester" in output
    assert "Main Hallway" in output
    assert "Health" in output
    assert "Security Alert" in output
    assert "Time Remaining" in output
    assert "System Integrity" in output

    assert "100/100" in output
    assert "10/100" in output
    assert "60/60" in output
    assert "75.5/100" in output


def test_display_inventory(
    captured_console: StringIO
) -> None:
    """Verify that collected items appear in the inventory."""

    player = Player("Tester")

    medkit = Item(
        "Medical Kit",
        "Restores up to 25 health.",
        "medical",
        25
    )

    player.add_item(medkit)

    display_inventory(player)

    output = captured_console.getvalue()

    assert "Inventory" in output
    assert "Medical Kit" in output
    assert "medical" in output
    assert "Restores up to 25 health." in output


def test_display_objectives(
    captured_console: StringIO
) -> None:
    """Verify that completed and pending objectives appear."""

    player = Player("Tester")

    # Complete the first objective.
    player.terminal_restored = True

    display_objectives(player)

    output = captured_console.getvalue()

    assert "Restore security terminal" in output
    assert "Restore network" in output
    assert "Escape facility" in output

    assert output.count("COMPLETE") == 1
    assert output.count("PENDING") == 2


def test_display_message(
    captured_console: StringIO
) -> None:
    """Verify that game messages are displayed."""

    display_message(
        "Network restored successfully.",
        "success"
    )

    output = captured_console.getvalue()

    assert "Network restored successfully." in output


def test_display_mission_win(
    captured_console: StringIO
) -> None:
    """Verify that the winning mission result is displayed."""

    display_mission_result(
        "WIN: You restored the network and escaped!"
    )

    output = captured_console.getvalue()

    assert "Mission Status" in output
    assert "WIN:" in output
    assert "You restored the network and escaped!" in output


# ==========================================
# BOUNDARY TEST CASES
# ==========================================


def test_resource_bar_maximum_boundary() -> None:
    """Verify that the resource bar cannot exceed its maximum."""

    bar = create_resource_bar(
        150,
        100,
        "green"
    )

    # All twenty sections should be filled.
    assert bar.plain.count("\u2588") == 20
    assert bar.plain.count("\u2591") == 0

    assert "100/100" in bar.plain


def test_resource_bar_minimum_boundary() -> None:
    """Verify that the resource bar cannot display negative values."""

    bar = create_resource_bar(
        -25,
        100,
        "green"
    )

    # All twenty sections should be empty.
    assert bar.plain.count("\u2588") == 0
    assert bar.plain.count("\u2591") == 20

    assert "0/100" in bar.plain


# ==========================================
# INVALID OR FAILURE TEST CASES
# ==========================================


def test_resource_bar_invalid_maximum() -> None:
    """Verify that an invalid maximum value raises an error."""

    with pytest.raises(ValueError):

        create_resource_bar(
            50,
            0,
            "green"
        )


def test_display_mission_loss(
    captured_console: StringIO
) -> None:
    """Verify that the losing mission result is displayed."""

    display_mission_result(
        "LOSE: Permanent lockdown activated."
    )

    output = captured_console.getvalue()

    assert "Mission Status" in output
    assert "LOSE:" in output
    assert "Permanent lockdown activated." in output