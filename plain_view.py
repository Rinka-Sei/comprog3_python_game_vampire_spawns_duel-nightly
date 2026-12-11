"""
plain_view.py - VIEW 1: the plain text interface required by the PDF.

Output format follows the sample runs line for line. All rules come from
engine.py; this file only prints and reads input.
"""

from engine import Duel, MOVE_KEYS


def show_instructions():
    print("Welcome Vampire Spawn!")
    print("Fight for the right to ascend into a Vampire Lord")
    print("Attempt to knock out your opponent.")
    print("Use your vampiric moves to outsmart your opponent.")


def show_status(duel):
    p1, p2 = duel.fighters
    print("==========")
    print("Player Status")
    print("----------")
    print(f"Player 1 ({p1.name})")
    print(f"Health: {p1.health}")
    print(f"Energy: {p1.energy}")
    print("----------")
    print(f"Player 2 ({p2.name})")
    print(f"Health: {p2.health}")
    print(f"Energy: {p2.energy}")
    print("==========")


def show_moves():
    print("Available Moves:")
    print("A. Dagger Slash (10 damage; energy: 6)")
    print("B. Vampiric Claws (40 damage; energy: 25)")
    print("C. Dodge: Bat Form (nullifies incoming attack; energy: 10)")
    print("D. Drain Life (deals 6 damage then heals self by 10; energy: 13)")
    print("E. Do nothing (energy: 0)")


def ask_move(duel, i):
    """Return player i's move. A player with 0 energy is forced to 'E'."""
    label = f"Player {i + 1}"
    name = duel.fighters[i].name
    if duel.must_skip(i):
        print(f"{label} ({name}) has no more energy. Skipping this turn...")
        return "E"

    move = input(f"{label} ({name}): ")
    while move not in MOVE_KEYS:
        print("Wrong Input. A, B, C, D, or E only.")
        move = input(f"{label} ({name}): ")
    return move


def show_round(duel, report):
    p1, p2 = duel.fighters
    print("Move Effects:")
    print(f"Player 1 ({p1.name}) uses {report.energy_used[0]} energy.")
    print(f"Player 2 ({p2.name}) received {report.damage_taken[1]} damage.")
    print(f"Player 2 ({p2.name}) uses {report.energy_used[1]} energy.")
    print(f"Player 1 ({p1.name}) received {report.damage_taken[0]} damage.")


def show_rest(duel, reports):
    print("3 nights have passed. Both vampire spawns shall rest...")
    for r in reports:
        label = f"Player {r.index + 1} {duel.fighters[r.index].name}"
        if r.full:
            print(f"{label} is able to have a complete rest.")
        else:
            print(f"{label} is too tired, and can only rest partially...")
        print(f"{label} heals for {r.heal} and replenishes {r.energy} energy.")


def show_result(duel):
    p1, p2 = duel.fighters
    result = duel.outcome()
    if result == "draw":
        print("Draw! Nobody ascends to a Vampire Lord...")
    elif result == "p1":
        print(f"Player 1 {p1.name} wins! Player 1 ascends to a Vampire Lord...")
    else:
        print(f"Player 2 {p2.name} wins! Player 2 ascends to a Vampire Lord...")


def battle_sequence(duel):
    duel.new_game()
    while duel.outcome() == "ongoing":
        print(f"=== Night {duel.night} ===")
        show_status(duel)
        show_moves()
        print("Players, what are your moves?")
        print("Please enter A, B, C, D, or E only")

        move1 = ask_move(duel, 0)
        move2 = ask_move(duel, 1)

        report = duel.play_round(move1, move2)
        show_round(duel, report)

        if duel.outcome() == "ongoing" and duel.rest_due:
            show_rest(duel, duel.rest())

    show_status(duel)
    show_result(duel)


def main():
    show_instructions()
    print("Players, enter your names...")
    name1 = input("Player 1: ")
    name2 = input("Player 2: ")
    duel = Duel(name1, name2)

    begin_again = "Y"
    while begin_again == "Y":
        print(f"Let the duel between {name1} and {name2} begin!")
        battle_sequence(duel)
        print("Would you like to Play Again?")
        begin_again = input("Type (Y) to Play Again: ")


if __name__ == "__main__":
    main()