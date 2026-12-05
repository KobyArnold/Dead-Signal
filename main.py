# Dead Signal - MS539 Core Developer Track
# This file manages the main game, including starting,
# saving, loading, and ending the game.

from player import Player
from world import create_world, hallway, get_choice
from persistence import save_game, load_game


def introduction() -> str:
    """Introduce the game and collect the player's name."""

    print("\n========== DEAD SIGNAL ==========")
    print("The year is 2042.")
    print("You are inside an underground research facility.")
    print("A network failure has triggered an emergency lockdown.")
    print("Your mission is to restore the network and escape.")

    name = input("\nEnter your specialist name: ").strip()

    return name


def main() -> None:
    """Manage the main gameplay loop and save system."""

    # Display the starting menu.
    print("\n========== DEAD SIGNAL ==========")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit Game")

    choice = get_choice("Choose (1-3): ", ("1", "2", "3"))

    # Allow the player to exit before starting.
    if choice == "3":
        print("Thank you for playing Dead Signal!")
        return

    # Load an existing saved game.
    if choice == "2":

        try:
            player, world = load_game()

            print("\nGame loaded successfully!")
            print(f"Welcome back, {player.name}!")

            player.show_status()

        except (OSError, ValueError, KeyError, TypeError) as error:

            print(f"\nUnable to load saved game: {error}")
            return

    # Create a new player and game world.
    else:

        player = Player(introduction())
        world = create_world()

        print(f"\nWelcome, Specialist {player.name}!")

        player.show_status()

        # Apply the starting resource changes.
        print("\nFive minutes have passed since the lockdown began.")

        player.change_resource("time", -5)
        player.change_resource("security", 5)

    # Continue gameplay until the player wins, loses,
    # or chooses to end exploration.
    playing = True

    while playing and player.mission_result() == "ONGOING":

        playing = hallway(player, world)

    # Allow the player to save if they voluntarily
    # end exploration before completing the mission.
    if player.mission_result() == "ONGOING":

        print("\nWould you like to save your progress?")

        save_choice = get_choice(
            "Save game? (y/n): ",
            ("y", "n")
        )

        if save_choice == "y":

            try:
                save_game(player, world)

                print("\nGame saved successfully!")
                print("Save file: savegame.json")

            except OSError as error:

                print(f"\nUnable to save game: {error}")

        else:

            print("\nGame progress was not saved.")

    # Display the final mission result.
    print("\n========== MISSION STATUS ==========")

    result = player.mission_result()

    if result == "ONGOING":

        print("Exploration ended voluntarily.")

    else:

        print(result)

    # Display the player's final information.
    player.show_status()

    print("\nThank you for playing Dead Signal!")


# Start the game when this file is executed directly.
if __name__ == "__main__":

    main()