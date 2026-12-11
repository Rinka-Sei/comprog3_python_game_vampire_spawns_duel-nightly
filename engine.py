"""
engine.py - the rules of the Vampire Spawn Duel, with NO input or output.

Both views (plain_view.py and tui_view.py) drive this same engine. The engine
only knows about fighters, moves and rounds; it never prints and never reads
the keyboard. That is what lets two completely different interfaces share one
set of rules.

Every loop in this project is driven purely by its condition.
"""

from dataclasses import dataclass
from typing import List, Tuple

# ---------------------------------------------------------------- constants
START_HEALTH = 100
START_ENERGY = 50
MAX_ENERGY = 50
ROUNDS_PER_NIGHT = 3

FULL_REST = (25, 20)      # (health, energy) when the fighter still has energy
PARTIAL_REST = (20, 13)   # (health, energy) when the fighter's energy is 0

DODGE = "C"
NOTHING = "E"


@dataclass(frozen=True)
class Move:
    key: str
    name: str
    damage: int
    heal: int
    cost: int


MOVES = {
    m.key: m
    for m in (
        Move("A", "Dagger Slash", 10, 0, 6),
        Move("B", "Vampiric Claws", 40, 0, 25),
        Move("C", "Dodge: Bat Form", 0, 0, 10),
        Move("D", "Drain Life", 6, 10, 13),
        Move("E", "Do nothing", 0, 0, 0),
    )
}
MOVE_KEYS = ("A", "B", "C", "D", "E")


# ---------------------------------------------------------------- data
@dataclass
class Fighter:
    name: str
    health: int = START_HEALTH
    energy: int = START_ENERGY

    def reset(self):
        self.health = START_HEALTH
        self.energy = START_ENERGY


@dataclass(frozen=True)
class RoundReport:
    """Everything that happened in one round, indexed [player1, player2]."""
    moves: Tuple[str, str]
    damage_taken: Tuple[int, int]
    healed: Tuple[int, int]
    energy_used: Tuple[int, int]      # nominal cost of the chosen move
    negated: Tuple[bool, bool]        # negated[i]: i's attack/drain was dodged


@dataclass(frozen=True)
class RestReport:
    index: int
    full: bool
    heal: int
    energy: int


# ---------------------------------------------------------------- the duel
class Duel:
    def __init__(self, name1: str, name2: str):
        self.fighters: List[Fighter] = [Fighter(name1), Fighter(name2)]
        self.night = 1      # counts every round, like the sample runs
        self.rounds = 0     # rounds since the last rest (0..3)

    # -- lifecycle
    def new_game(self):
        self.fighters[0].reset()
        self.fighters[1].reset()
        self.night = 1
        self.rounds = 0

    # -- queries
    def must_skip(self, i: int) -> bool:
        """A fighter with 0 energy can only do nothing until the next rest."""
        return self.fighters[i].energy <= 0

    def outcome(self) -> str:
        """'ongoing', 'draw', 'p1' or 'p2' (the winner)."""
        out1 = self.fighters[0].health <= 0
        out2 = self.fighters[1].health <= 0
        if out1 and out2:
            return "draw"
        if out1:
            return "p2"
        if out2:
            return "p1"
        return "ongoing"

    @property
    def rest_due(self) -> bool:
        return self.rounds == ROUNDS_PER_NIGHT

    # -- actions
    def _effective(self, i: int, move: str) -> str:
        return NOTHING if self.must_skip(i) else move

    def play_round(self, move1: str, move2: str) -> RoundReport:
        """Resolve both moves at the same time and update the fighters."""
        moves = (self._effective(0, move1), self._effective(1, move2))
        f = self.fighters

        dodged_by_opponent = (moves[1] == DODGE, moves[0] == DODGE)
        negated = (
            MOVES[moves[0]].damage > 0 and dodged_by_opponent[0],
            MOVES[moves[1]].damage > 0 and dodged_by_opponent[1],
        )

        damage_taken = [0, 0]
        healed = [0, 0]
        used = [0, 0]
        for i in (0, 1):
            mv = MOVES[moves[i]]
            used[i] = mv.cost
            if not dodged_by_opponent[i]:
                if mv.damage > 0:
                    damage_taken[1 - i] = mv.damage
                if mv.heal > 0:
                    healed[i] = mv.heal

        # Energy never goes below 0. Health is only judged AFTER everything is
        # applied, so Drain Life can bring a fighter back above 0.
        for i in (0, 1):
            new_energy = f[i].energy - used[i]
            if new_energy < 0:
                new_energy = 0
            f[i].energy = new_energy

            after_damage = f[i].health - damage_taken[i]
            f[i].health = after_damage + healed[i]

        self.rounds += 1
        self.night += 1
        return RoundReport(
            moves=moves,
            damage_taken=tuple(damage_taken),
            healed=tuple(healed),
            energy_used=tuple(used),
            negated=negated,
        )

    def rest(self) -> List[RestReport]:
        """Both fighters rest in their coffins; resets the 3-round counter."""
        reports = []
        for i in (0, 1):
            fighter = self.fighters[i]
            full = fighter.energy > 0
            heal, regen = FULL_REST if full else PARTIAL_REST
            fighter.health = fighter.health + heal
            new_energy = fighter.energy + regen
            if new_energy > MAX_ENERGY:
                new_energy = MAX_ENERGY
            fighter.energy = new_energy
            reports.append(RestReport(i, full, heal, regen))
        self.rounds = 0
        return reports