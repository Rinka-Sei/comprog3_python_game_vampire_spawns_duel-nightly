"""
tests/test_engine_and_procedural.py - Unit tests for engine.py and
vampire_duel_plain.py parity against BSIT2-1 Project Specifications.

Follows project guard rails: Python 3 stdlib only, zero loop-control
statements (no break, continue, pass, or exit).
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import engine
import vampire_duel_plain


def run_procedural_with_inputs(inputs):
    """Run vampire_duel_plain.main() with scripted input() responses."""
    it = iter(inputs)
    buf = io.StringIO()

    def fake_input(_prompt=""):
        return next(it)

    with patch("builtins.input", side_effect=fake_input), redirect_stdout(buf):
        vampire_duel_plain.main()
    return buf.getvalue()


class TestEngineDuel(unittest.TestCase):
    """Unit tests for the pure rules engine in engine.py."""

    def test_initial_state_and_new_game_reset(self):
        """Fighters start at 100 HP / 50 EN and reset cleanly on new_game()."""
        duel = engine.Duel("Alucard", "Dracula")
        self.assertEqual(duel.night, 1)
        self.assertEqual(duel.rounds, 0)
        self.assertEqual(duel.outcome(), "ongoing")
        self.assertEqual((duel.fighters[0].health, duel.fighters[0].energy), (100, 50))
        self.assertEqual((duel.fighters[1].health, duel.fighters[1].energy), (100, 50))

        duel.play_round("B", "A")
        duel.new_game()
        self.assertEqual(duel.night, 1)
        self.assertEqual(duel.rounds, 0)
        self.assertEqual((duel.fighters[0].health, duel.fighters[0].energy), (100, 50))
        self.assertEqual((duel.fighters[1].health, duel.fighters[1].energy), (100, 50))

    def test_energy_clamped_at_zero_when_cost_exceeds_remaining(self):
        """A fighter with >0 energy can use any move; energy clamps to 0."""
        duel = engine.Duel("P1", "P2")
        duel.fighters[0].energy = 3
        rep = duel.play_round("B", "E")
        self.assertEqual(rep.energy_used[0], 25)
        self.assertEqual(duel.fighters[0].energy, 0)
        self.assertEqual(duel.fighters[1].health, 60)
        self.assertTrue(duel.must_skip(0))

    def test_zero_energy_forces_do_nothing(self):
        """A fighter at 0 energy is forced to 'E' regardless of passed move."""
        duel = engine.Duel("P1", "P2")
        duel.fighters[0].energy = 0
        rep = duel.play_round("B", "E")
        self.assertEqual(rep.moves[0], "E")
        self.assertEqual(rep.energy_used[0], 0)
        self.assertEqual(duel.fighters[1].health, 100)

    def test_drain_life_uncapped_health_and_zero_hp_survival(self):
        """Health can exceed 100, and Drain Life saves a fighter hitting 0 HP."""
        duel = engine.Duel("P1", "P2")
        duel.play_round("D", "E")
        self.assertEqual(duel.fighters[0].health, 110)

        duel2 = engine.Duel("P1", "P2")
        duel2.fighters[0].health = 10
        duel2.play_round("D", "A")
        self.assertEqual(duel2.fighters[0].health, 10)
        self.assertEqual(duel2.outcome(), "ongoing")

    def test_dodge_negates_attack_and_drain_life_heal(self):
        """Dodge (C) negates incoming damage and cancels opponent Drain Life heal."""
        duel = engine.Duel("P1", "P2")
        rep = duel.play_round("C", "D")
        self.assertTrue(rep.negated[1])
        self.assertEqual(duel.fighters[0].health, 100)
        self.assertEqual(duel.fighters[1].health, 100)
        self.assertEqual(duel.fighters[0].energy, 40)
        self.assertEqual(duel.fighters[1].energy, 37)

    def test_rest_full_vs_partial_and_energy_cap(self):
        """Full rest (+25/+20 capped at 50) vs partial rest (+20/+13) every 3 rounds."""
        duel = engine.Duel("P1", "P2")
        duel.fighters[0].energy = 0
        duel.fighters[1].energy = 45
        duel.rounds = 3
        self.assertTrue(duel.rest_due)

        reports = duel.rest()
        self.assertFalse(reports[0].full)
        self.assertEqual((duel.fighters[0].health, duel.fighters[0].energy), (120, 13))
        self.assertTrue(reports[1].full)
        self.assertEqual((duel.fighters[1].health, duel.fighters[1].energy), (125, 50))
        self.assertEqual(duel.rounds, 0)

    def test_outcomes_p1_p2_draw(self):
        """Verify p1, p2, and draw outcome detection."""
        duel = engine.Duel("P1", "P2")
        duel.fighters[0].health = 0
        self.assertEqual(duel.outcome(), "p2")

        duel.new_game()
        duel.fighters[1].health = -5
        self.assertEqual(duel.outcome(), "p1")

        duel.fighters[0].health = 0
        self.assertEqual(duel.outcome(), "draw")


class TestProceduralParity(unittest.TestCase):
    """Verify vampire_duel_plain.py matches PDF Sample Runs and Test Plan."""

    def test_procedural_sample2_draw_and_replay(self):
        """Procedural version matches Sample Run 2 draw and replay without re-asking names."""
        out = run_procedural_with_inputs([
            "Der Ewig", "Vlad",
            "B", "B",
            "B", "B",
            "A", "A",
            "A", "A",
            "B", "B",
            "Y",
            "B", "B", "B", "B", "B", "B",
            "N",
        ])
        self.assertIn("Draw! Nobody ascends to a Vampire Lord...", out)
        self.assertEqual(out.count("Players, enter your names..."), 1)
        self.assertEqual(out.count("Let the duel between Der Ewig and Vlad begin!"), 2)

    def test_procedural_invalid_input_and_drain_life_save(self):
        """Procedural version rejects invalid move inputs and saves 0-HP Drain Life."""
        out = run_procedural_with_inputs([
            "P1", "P2",
            "1", "b", "Dagger Slash", "", "B", "B",
            "B", "B",
            "D", "B",
            "B", "B",
            "N",
        ])
        self.assertEqual(out.count("Wrong Input. A, B, C, D, or E only."), 4)
        self.assertIn("Health: 10\nEnergy: 0", out)
        self.assertIn("Player 2 P2 wins! Player 2 ascends to a Vampire Lord...", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
