# Dead Signal - Main Game
# This file controls the main game loop, startup menu,
# saving, loading, and the final mission result.

from player import Player
from world import create_world, hallway, get_choice
from persistence import save_game, load_game

# Import the Rich display functions.
from display import (
    display_title,
    display_menu,
    display_message,
    display_mission_result
)


def introduction() -> str:
    """Introduce the game's story and collect the player's name."""

    # The title is already displayed in the main menu,
    # so it does not need to be displayed again.

    display_message("The year is 2042.")

    display_message(
        "You are inside an underground research facility."
    )

    display_message(
        "A network failure has triggered an emergency lockdown.",
        "warning"
    )

    display_message(
        "Your mission is to restore the network and escape."
    )

    name = input("\nEnter your specialist name: ").strip()

    return name


def main() -> None:
    """Manage the main gameplay loop and save system."""

    display_title()

    # Display the startup menu using Rich.
    display_menu(
        "Main Menu",
        {
            "1": "New Game",
            "2": "Load Game",
            "3": "Exit Game"
        }
    )

    choice = get_choice(
        "Choose (1-3): ",
        ("1", "2", "3")
    )

    # Allow the player to exit from the main menu.
    if choice == "3":

        display_message(
            "Thank you for playing Dead Signal!"
        )

        return

    # Load an existing saved game.
    if choice == "2":

        try:

            player, world = load_game()

            display_message(
                "Game loaded successfully!",
                "success"
            )

            display_message(
                f"Welcome back, {player.name}!"
            )

            player.show_status()

        # Handle missing files, corrupted JSON, and invalid save data.
        except (OSError, ValueError, KeyError, TypeError) as error:

            display_message(
                f"Unable to load saved game: {error}",
                "danger"
            )

            return

    # Create a new player and game world.
    else:

        player = Player(introduction())

        world = create_world()

        display_message(
            f"Welcome, Specialist {player.name}!",
            "success"
        )

        display_message(
            "Five minutes have passed since the lockdown began.",
            "warning"
        )

        # Apply the initial lockdown penalties.
        player.change_resource("time", -5)

        player.change_resource("security", 5)

        # Display the player's status after applying the penalties.
        # This ensures the displayed information is accurate.
        player.show_status()

    playing = True

    # Continue the game until the player exits, wins, or loses.
    while playing and player.mission_result() == "ONGOING":

        playing = hallway(player, world)

    # Allow the player to save if the mission is still ongoing.
    if player.mission_result() == "ONGOING":

        display_message(
            "Would you like to save your progress?",
            "warning"
        )

        save_choice = get_choice(
            "Save game? (y/n): ",
            ("y", "n")
        )

        if save_choice == "y":

            try:

                save_game(player, world)

                display_message(
                    "Game saved successfully!",
                    "success"
                )

                display_message(
                    "Save file: savegame.json"
                )

            # Handle errors that prevent the save file from being written.
            except OSError as error:

                display_message(
                    f"Unable to save game: {error}",
                    "danger"
                )

        else:

            display_message(
                "Game progress was not saved.",
                "warning"
            )

    # Display the final mission result using Rich.
    display_mission_result(player.mission_result())

    # Display the player's final resources and objectives.
    player.show_status()

    display_message(
        "Thank you for playing Dead Signal!"
    )


# Start the game when this file is executed.
if __name__ == "__main__":

    main()