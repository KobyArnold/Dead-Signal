# Dead Signal - MS539 Core Developer Track
# This file uses the Rich external library to improve
# the visual appearance of the game in the terminal.

from typing import TYPE_CHECKING

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text


# Import Player for type checking without causing
# a circular import between player.py and display.py.
if TYPE_CHECKING:
    from player import Player


# Create a console object that can be used throughout the game.
console = Console()


def display_title() -> None:
    """Display the game's title and emergency lockdown message."""

    title = Text("D E A D  S I G N A L", style="bold cyan")

    title.append(
        "\nEMERGENCY LOCKDOWN ACTIVE",
        style="bold red"
    )

    console.print(
        Panel(
            title,
            border_style="cyan",
            padding=(1, 4)
        )
    )


def display_menu(title: str, options: dict[str, str]) -> None:
    """Display a formatted menu containing available actions."""

    table = Table(title=title, border_style="cyan")

    table.add_column("Option", style="bold cyan")
    table.add_column("Action", style="white")

    # Add each available option to the menu.
    for number, action in options.items():
        table.add_row(number, action)

    console.print(table)


def create_resource_bar(
    value: float,
    maximum: float = 100,
    color: str = "green"
) -> Text:
    """Create a colored progress bar for a player resource."""

    # Prevent an invalid maximum value.
    if maximum <= 0:
        raise ValueError("Maximum must be greater than zero.")

    # Keep the displayed value within the allowed boundaries.
    value = max(0, min(maximum, value))

    bar_length = 20

    filled = int((value / maximum) * bar_length)
    empty = bar_length - filled

    # Create the filled and empty sections of the bar.
    bar = Text()

    # Unicode escape sequences prevent encoding problems
    # when moving the Python files between computers.
    bar.append("\u2588" * filled, style=color)
    bar.append("\u2591" * empty, style="bright_black")

    bar.append(f" {value:g}/{maximum:g}")

    return bar


def display_status(player: "Player") -> None:
    """Display the player's resources, inventory, and objectives."""

    console.print(
        Panel(
            Text(
                f"Specialist: {player.name}\n"
                f"Location: {player.current_location}"
            ),
            title="Player Information",
            border_style="cyan"
        )
    )

    # Create a table containing the player's survival resources.
    table = Table(
        title="Player Resources",
        border_style="cyan"
    )

    table.add_column("Resource", style="bold white")
    table.add_column("Current Status")

    table.add_row(
        "Health",
        create_resource_bar(player.health, 100, "green")
    )

    table.add_row(
        "Security Alert",
        create_resource_bar(player.security, 100, "red")
    )

    # Use the maximum time defined in the Player class.
    table.add_row(
        "Time Remaining",
        create_resource_bar(
            player.time,
            player.RESOURCE_LIMITS["time"],
            "yellow"
        )
    )

    table.add_row(
        "System Integrity",
        create_resource_bar(player.integrity, 100, "cyan")
    )

    console.print(table)

    display_inventory(player)
    display_objectives(player)


def display_inventory(player: "Player") -> None:
    """Display the player's current inventory."""

    table = Table(title="Inventory", border_style="cyan")

    table.add_column("Item", style="green")
    table.add_column("Category", style="yellow")
    table.add_column("Description")

    # Display a message if the player has no items.
    if not player.inventory:

        table.add_row(
            "Empty",
            "-",
            "No items collected."
        )

    else:

        for item in player.inventory:

            table.add_row(
                item.name,
                item.category,
                item.description
            )

    console.print(table)


def display_objectives(player: "Player") -> None:
    """Display the completion status of each mission objective."""

    table = Table(
        title="Mission Objectives",
        border_style="cyan"
    )

    table.add_column("Objective")
    table.add_column("Status")

    objectives = {
        "Restore security terminal": player.terminal_restored,
        "Restore network": player.network_restored,
        "Escape facility": player.escaped
    }

    # Display completed and incomplete objectives.
    for objective, completed in objectives.items():

        if completed:
            status = Text("COMPLETE", style="bold green")

        else:
            status = Text("PENDING", style="bold yellow")

        table.add_row(objective, status)

    console.print(table)


def display_message(
    message: str,
    message_type: str = "info"
) -> None:
    """Display a color-coded game message."""

    styles = {
        "info": "cyan",
        "success": "bold green",
        "warning": "bold yellow",
        "danger": "bold red"
    }

    # Use cyan if an unknown message type is provided.
    style = styles.get(message_type, "cyan")

    console.print(Text(message, style=style))


def display_mission_result(result: str) -> None:
    """Display the final mission result inside a formatted panel."""

    if result.startswith("WIN"):
        color = "green"

    elif result.startswith("LOSE"):
        color = "red"

    else:
        color = "yellow"
        result = "Exploration ended voluntarily."

    console.print(
        Panel(
            Text(result, style=f"bold {color}"),
            title="Mission Status",
            border_style=color
        )
    )