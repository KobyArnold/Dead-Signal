
# Dead Signal - MS539 Core Developer Track
# This file creates the world and handles gameplay.

from player import Player
from item import Item
from hazard import Hazard
from location import Location
from events import random_event


def create_world() -> dict[str, Location]:
    """Create the facility and connect its locations, items, and hazards."""

    # Create objects for each location in the facility.
    world = {
        "Main Hallway": Location(
            "Main Hallway",
            "Several doors lead deeper into the facility."
        ),

        "Storage Room": Location(
            "Storage Room",
            "Three equipment lockers line the wall."
        ),

        "Security Terminal": Location(
            "Security Terminal",
            "A damaged access terminal blocks the server room."
        ),

        "Server Room": Location(
            "Server Room",
            "The main network is offline."
        ),

        "Emergency Exit": Location(
            "Emergency Exit",
            "The emergency doors lead to the surface."
        )
    }

    # Connect the main hallway to the other locations.
    hallway = world["Main Hallway"]

    hallway.add_exit("1", "Security Terminal")
    hallway.add_exit("2", "Storage Room")
    hallway.add_exit("3", "Server Room")
    hallway.add_exit("4", "Emergency Exit")

    # Allow the player to return to the main hallway.
    for destination in hallway.exits.values():

        world[destination].add_exit("back", "Main Hallway")

    # Get the storage room object.
    storage = world["Storage Room"]

    # Create the Level 2 Keycard object.
    storage.add_item(
        "1",
        Item(
            "Level 2 Keycard",
            "Unlocks the security terminal.",
            "access",
            0
        )
    )

    # Create the Medical Kit object.
    storage.add_item(
        "2",
        Item(
            "Medical Kit",
            "Restores up to 25 health.",
            "medical",
            25
        )
    )

    # Create the Repair Tools object.
    storage.add_item(
        "3",
        Item(
            "Repair Tools",
            "Repairs the main network.",
            "equipment",
            0
        )
    )

    # Create the Electrical Sparks hazard.
    storage.add_hazard(
        Hazard(
            "Electrical Sparks",
            "Damaged wiring erupts in sparks!",
            "health",
            10
        )
    )

    # Create the Security Alarm hazard.
    storage.add_hazard(
        Hazard(
            "Security Alarm",
            "A motion sensor activates!",
            "security",
            10
        )
    )

    return world


def get_choice(prompt: str, options: tuple[str, ...]) -> str:
    """Keep asking until the player enters a valid choice."""

    while True:

        choice = input(prompt).strip()

        # Check if the player's choice is valid.
        if choice in options:

            return choice

        print("Invalid choice. Choose:", ", ".join(options))


def search_locker(
    player: Player,
    location: Location,
    locker: str
) -> None:
    """Search a locker and transfer its item to the player."""

    # Check if the locker has already been searched.
    if locker not in location.items:

        print("This locker has already been searched.")

        return

    # Searching a locker takes five minutes.
    player.change_resource("time", -5)

    # Stop the search if the player runs out of time.
    if player.time <= 0:

        print("The lockdown activates before you finish searching!")

        return

    # Get the Item object from the locker.
    item = location.items[locker]

    # Add the Item object to the player's inventory.
    if player.add_item(item):

        # Remove the item from the location.
        location.remove_item(locker)

        print(f"You found: {item.name}. Searching consumed 5 minutes.")

        # Display information about the collected item.
        item.show_details()

    # Generate a random event after searching the locker.
    random_event(player, location)


def storage_room(player: Player, location: Location) -> None:
    """Allow the player to search the storage lockers."""

    # Continue displaying the menu while the mission is active.
    while player.mission_result() == "ONGOING":

        print("1. Locker A - Security Equipment")
        print("2. Locker B - Medical Supplies")
        print("3. Locker C - Maintenance Equipment")
        print("4. Return to Hallway")

        choice = get_choice(
            "Choose (1-4): ",
            ("1", "2", "3", "4")
        )

        # Return to the hallway if the player selects option 4.
        if choice == "4":

            return

        # Search the selected locker.
        search_locker(player, location, choice)


def security_terminal(player: Player) -> None:
    """Restore the terminal if the player has the required keycard and time."""

    # Check if the player has the required keycard.
    if not player.has_item("Level 2 Keycard"):

        print("ACCESS DENIED: Level 2 security keycard required.")

    # Check if the terminal has already been restored.
    elif player.terminal_restored:

        print("The terminal has already been restored.")

    else:

        # Restoring the terminal takes ten minutes.
        player.change_resource("time", -10)

        # Check if the player has run out of time.
        if player.time <= 0:

            print("The lockdown completes before you finish repairs!")

            return

        # Reduce the security alert after restoring the terminal.
        player.change_resource("security", -5)

        # Update the player's mission progress.
        player.terminal_restored = True

        print("ACCESS GRANTED. Security terminal restored!")


def server_room(player: Player) -> None:
    """Repair the main network after the terminal has been restored."""

    # Check if the security terminal has been restored.
    if not player.terminal_restored:

        print("The server room remains locked until the terminal is restored.")

    # Check if the player has the repair tools.
    elif not player.has_item("Repair Tools"):

        print("You need repair tools from the storage room.")

    # Prevent the player from restoring the network more than once.
    elif player.network_restored:

        print("The network is already restored.")

    else:

        # Repairing the network takes ten minutes.
        player.change_resource("time", -10)

        # Check if the player has run out of time.
        if player.time <= 0:

            print("The lockdown completes before the network can reboot!")

            return

        # Restore the system integrity to 100 percent.
        player.change_resource("integrity", 24.5)

        # Update the player's mission progress.
        player.network_restored = True

        print("Network restored! Emergency exit controls are online.")


def emergency_exit(player: Player) -> None:
    """Allow the player to escape after restoring the network."""

    # Check if the network has been restored.
    if not player.network_restored:

        print("Exit locked. Restore the main network first.")

    else:

        # Mark the player as having escaped.
        player.escaped = True

        print("The emergency doors open. You reach the surface!")


def hallway(player: Player, world: dict[str, Location]) -> bool:
    """Display the hallway menu and process the player's next action."""

    # Get the main hallway Location object.
    location = world["Main Hallway"]

    # Update the player's current location.
    player.move_to(location.name)

    # Mark the location as visited and display its information.
    location.enter()

    print("1. Access Security Terminal")
    print("2. Enter Storage Room")
    print("3. Enter Server Room")
    print("4. Approach Emergency Exit")
    print("5. View Player Status")
    print("6. Use Medical Kit")
    print("7. End Exploration")

    # Get a valid choice from the player.
    choice = get_choice(
        "Choose (1-7): ",
        tuple("1234567")
    )

    # Check if the choice leads to another location.
    if choice in location.exits:

        # Get the destination Location object.
        destination = world[location.exits[choice]]

        # Prevent access to the locked server room.
        if choice == "3" and not player.terminal_restored:

            server_room(player)

            return True

        # Move the player to the selected location.
        player.move_to(destination.name)

        # Display the location and mark it as visited.
        destination.enter()

        # Perform the action for the selected location.
        if choice == "1":

            security_terminal(player)

        elif choice == "2":

            storage_room(player, destination)

        elif choice == "3":

            server_room(player)

        elif choice == "4":

            emergency_exit(player)

        # Return to the hallway if the mission is still active.
        if player.mission_result() == "ONGOING":

            player.move_to(destination.exits["back"])

    # Display the player's current information.
    elif choice == "5":

        player.show_status()

    # Allow the player to use a medical kit.
    elif choice == "6":

        if player.use_medkit():

            print("Medical kit used. Health restored by up to 25.")

        else:

            print("No medical kit available, or health is already full.")

    # Allow the player to voluntarily end the game.
    else:

        print("You ended the investigation.")

        return False

    return True
