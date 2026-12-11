"""
Vampire Spawn Duel - Standalone Python 3 CLI Version
Group 3: Almeda, Tambis, Espejo

Constraints honoured:
- Pure Python 3 standard library.
- Uses functions and lists for player state and move tables.
- Explicit step-by-step simulation and computation (no computation shortcuts).
- Every loop is driven purely by its condition (zero break, continue, pass, or exit).
"""

# ---------------------------------------------------------------- constants
START_HEALTH = 100
START_ENERGY = 50
MAX_ENERGY = 50
ROUNDS_PER_NIGHT_CYCLE = 3

FULL_REST_HEAL = 25
FULL_REST_ENERGY = 20
PARTIAL_REST_HEAL = 20
PARTIAL_REST_ENERGY = 13

# Move attributes stored in parallel lists
MOVE_KEYS = ["A", "B", "C", "D", "E"]
MOVE_NAMES = [
    "Dagger Slash",
    "Vampiric Claws",
    "Dodge: Bat Form",
    "Drain Life",
    "Do nothing",
]
MOVE_DAMAGE = [10, 40, 0, 6, 0]
MOVE_HEAL = [0, 0, 0, 10, 0]
MOVE_COST = [6, 25, 10, 13, 0]


# ---------------------------------------------------------------- helpers
def get_move_index(move_key):
    """Find index of move_key in MOVE_KEYS using a condition-driven loop."""
    idx = 0
    found = -1
    while idx < len(MOVE_KEYS) and found == -1:
        if MOVE_KEYS[idx] == move_key:
            found = idx
        idx = idx + 1
    return found


def create_player(name):
    """Represent a player as a list: [name, health, energy]."""
    return [name, START_HEALTH, START_ENERGY]


def reset_player(player):
    """Reset health and energy to starting values while keeping the player's name."""
    player[1] = START_HEALTH
    player[2] = START_ENERGY


# ---------------------------------------------------------------- display
def show_instructions():
    print("Welcome Vampire Spawn!")
    print("Fight for the right to ascend into a Vampire Lord")
    print("Attempt to knock out your opponent.")
    print("Use your vampiric moves to outsmart your opponent.")


def show_status(p1, p2):
    print("==========")
    print("Player Status")
    print("----------")
    print(f"Player 1 ({p1[0]})")
    print(f"Health: {p1[1]}")
    print(f"Energy: {p1[2]}")
    print("----------")
    print(f"Player 2 ({p2[0]})")
    print(f"Health: {p2[1]}")
    print(f"Energy: {p2[2]}")
    print("==========")


def show_moves():
    print("Available Moves:")
    print("A. Dagger Slash (10 damage; energy: 6)")
    print("B. Vampiric Claws (40 damage; energy: 25)")
    print("C. Dodge: Bat Form (nullifies incoming attack; energy: 10)")
    print("D. Drain Life (deals 6 damage then heals self by 10; energy: 13)")
    print("E. Do nothing (energy: 0)")


# ---------------------------------------------------------------- input
def is_valid_move(move):
    """Return True if move is one of 'A', 'B', 'C', 'D', 'E'."""
    idx = 0
    valid = False
    while idx < len(MOVE_KEYS) and not valid:
        if move == MOVE_KEYS[idx]:
            valid = True
        idx = idx + 1
    return valid


def ask_move(player, label):
    """Return a move for the player. Out of energy -> forced 'E'."""
    if player[2] <= 0:
        print(f"{label} ({player[0]}) has no more energy. Skipping this turn...")
        return "E"

    move = input(f"{label} ({player[0]}): ")
    while not is_valid_move(move):
        print("Wrong Input. A, B, C, D, or E only.")
        move = input(f"{label} ({player[0]}): ")
    return move


# ---------------------------------------------------------------- mechanics
def resolve_round(p1, p2, move1, move2):
    """Apply both moves simultaneously step-by-step and print the move effects."""
    idx1 = get_move_index(move1)
    idx2 = get_move_index(move2)

    raw_dmg_to_p2 = MOVE_DAMAGE[idx1]
    raw_heal_p1 = MOVE_HEAL[idx1]
    cost1 = MOVE_COST[idx1]

    raw_dmg_to_p1 = MOVE_DAMAGE[idx2]
    raw_heal_p2 = MOVE_HEAL[idx2]
    cost2 = MOVE_COST[idx2]

    # Dodge ('C') nullifies incoming attack AND cancels Drain Life healing
    if move2 == "C":
        dmg_to_p2 = 0
        heal_p1 = 0
    else:
        dmg_to_p2 = raw_dmg_to_p2
        heal_p1 = raw_heal_p1

    if move1 == "C":
        dmg_to_p1 = 0
        heal_p2 = 0
    else:
        dmg_to_p1 = raw_dmg_to_p1
        heal_p2 = raw_heal_p2

    print("Move Effects:")

    # Step-by-step energy deduction clamped at 0
    new_en_1 = p1[2] - cost1
    if new_en_1 < 0:
        new_en_1 = 0
    p1[2] = new_en_1

    new_en_2 = p2[2] - cost2
    if new_en_2 < 0:
        new_en_2 = 0
    p2[2] = new_en_2

    # Step-by-step health update (damage applied, then self-heal applied)
    p1_after_dmg = p1[1] - dmg_to_p1
    p1[1] = p1_after_dmg + heal_p1

    p2_after_dmg = p2[1] - dmg_to_p2
    p2[1] = p2_after_dmg + heal_p2

    print(f"Player 1 ({p1[0]}) uses {cost1} energy.")
    print(f"Player 2 ({p2[0]}) received {dmg_to_p2} damage.")
    print(f"Player 2 ({p2[0]}) uses {cost2} energy.")
    print(f"Player 1 ({p1[0]}) received {dmg_to_p1} damage.")


def rest_player(player, label):
    if player[2] == 0:
        heal = PARTIAL_REST_HEAL
        regen = PARTIAL_REST_ENERGY
        print(f"{label} {player[0]} is too tired, and can only rest partially...")
    else:
        heal = FULL_REST_HEAL
        regen = FULL_REST_ENERGY
        print(f"{label} {player[0]} is able to have a complete rest.")

    # Health has no upper cap
    player[1] = player[1] + heal

    # Energy is capped at MAX_ENERGY (50)
    new_energy = player[2] + regen
    if new_energy > MAX_ENERGY:
        new_energy = MAX_ENERGY
    player[2] = new_energy

    print(f"{label} {player[0]} heals for {heal} and replenishes {regen} energy.")


def rest_both(p1, p2):
    print(f"{ROUNDS_PER_NIGHT_CYCLE} nights have passed. Both vampire spawns shall rest...")
    rest_player(p1, "Player 1")
    rest_player(p2, "Player 2")


def declare_result(p1, p2):
    if p1[1] <= 0 and p2[1] <= 0:
        print("Draw! Nobody ascends to a Vampire Lord...")
    elif p1[1] <= 0:
        print(f"Player 2 {p2[0]} wins! Player 2 ascends to a Vampire Lord...")
    else:
        print(f"Player 1 {p1[0]} wins! Player 1 ascends to a Vampire Lord...")


# ---------------------------------------------------------------- battle
def battle_sequence(p1, p2):
    reset_player(p1)
    reset_player(p2)

    night = 1
    rounds = 0

    while p1[1] > 0 and p2[1] > 0:
        print(f"=== Night {night} ===")
        show_status(p1, p2)
        show_moves()
        print("Players, what are your moves?")
        print("Please enter A, B, C, D, or E only")

        move1 = ask_move(p1, "Player 1")
        move2 = ask_move(p2, "Player 2")

        resolve_round(p1, p2, move1, move2)

        rounds = rounds + 1
        night = night + 1

        # Rest only if the duel is still going and 3 rounds have passed
        if p1[1] > 0 and p2[1] > 0 and rounds == ROUNDS_PER_NIGHT_CYCLE:
            rest_both(p1, p2)
            rounds = 0

    show_status(p1, p2)
    declare_result(p1, p2)


# ---------------------------------------------------------------- main
def main():
    show_instructions()
    print("Players, enter your names...")
    p1 = create_player(input("Player 1: "))
    p2 = create_player(input("Player 2: "))

    begin_again = "Y"
    while begin_again == "Y":
        print(f"Let the duel between {p1[0]} and {p2[0]} begin!")
        battle_sequence(p1, p2)
        print("Would you like to Play Again?")
        begin_again = input("Type (Y) to Play Again: ")


if __name__ == "__main__":
    main()