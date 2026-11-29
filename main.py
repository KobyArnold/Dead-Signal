
# Dead Signal - MS539 Core Developer Track
# This file starts the game and controls the main game loop.

from player import Player
from world import create_world, hallway


def introduction() -> str:
    """Display the introduction and return the player's name."""

    print("========== DEAD SIGNAL ==========")
    print("Year: 2042 | Underground Research Facility")
    print("A network failure has triggered an emergency lockdown.")
    print("Restore the security network and escape before time runs out.")

    return input("Enter your name: ").strip()


def main() -> None:
    """Create the player and world, run the game, and display the ending."""

    # Create the player using the Player class.
    player = Player(introduction())

    # Create the world and its objects.
    world = create_world()

    print(f"\nWelcome, {player.name}. Your mission begins now.")

    # Display the player's starting information.
    player.show_status()

    # Apply the starting changes to the player's resources.
    print("\nFive minutes pass as the security alert increases.")

    player.change_resource("time", -5)
    player.change_resource("security", 5)

    # This variable controls whether the game continues.
    playing = True

    # Keep the game running until the player wins, loses, or quits.
    while playing and player.mission_result() == "ONGOING":

        playing = hallway(player, world)

    # Display the final mission results.
    print("\n========== MISSION STATUS ==========")

    result = player.mission_result()

    if result == "ONGOING":

        print("Mission ended voluntarily.")

    else:

        print(result)

    # Display the player's final information.
    player.show_status()

    print(f"Thank you for playing, {player.name}.")


# Start the game when main.py is executed.
if __name__ == "__main__":

    main()
