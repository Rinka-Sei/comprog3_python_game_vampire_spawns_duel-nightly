"""
test_plan_suite.py - Automated unit tests mapped to the FINALS Test Plan
(Checkpoints #1 to #7, Cases #1 to #36).
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import engine
import plain_view


QUICK_KO_EXIT = ["B", "B", "B", "B", "B", "B", "N"]


def run_plain_with_inputs(inputs):
    """Run plain_view.main() with a scripted list of input() responses."""
    it = iter(inputs)
    buf = io.StringIO()

    def fake_input(_prompt=""):
        return next(it)

    with patch("builtins.input", side_effect=fake_input), redirect_stdout(buf):
        plain_view.main()
    return buf.getvalue()


class TestVampireDuelTestPlan(unittest.TestCase):
    results = {}

    def record(self, case_id, passed, detail=""):
        self.results[case_id] = (passed, detail)
        self.assertTrue(passed, f"Case #{case_id} failed: {detail}")

    # --- CHECKPOINT #1: GAME START (Cases #1 - #3) ---
    def test_checkpoint_1_start_names_status_and_moves(self):
        out = run_plain_with_inputs(["Vamp Helsing", "Dracula"] + QUICK_KO_EXIT)

        c1 = (
            "Welcome Vampire Spawn!" in out
            and "Fight for the right to ascend into a Vampire Lord" in out
        )
        self.record(1, c1, "Instructions missing on start")

        c2 = (
            "Player 1 (Vamp Helsing)" in out
            and "Health: 100" in out
            and "Energy: 50" in out
            and "Player 2 (Dracula)" in out
        )
        self.record(2, c2, "Names or initial status (100 HP / 50 EN) missing")

        c3 = (
            "Available Moves:" in out
            and "A. Dagger Slash (10 damage; energy: 6)" in out
            and "B. Vampiric Claws (40 damage; energy: 25)" in out
            and "C. Dodge: Bat Form (nullifies incoming attack; energy: 10)" in out
            and "D. Drain Life (deals 6 damage then heals self by 10; energy: 13)" in out
            and "E. Do nothing (energy: 0)" in out
        )
        self.record(3, c3, "Available moves list missing or incorrect")

    # --- CHECKPOINT #2: INVALID PLAYER MOVE INPUT (Cases #4 - #6) ---
    def test_checkpoint_2_invalid_move_inputs(self):
        out = run_plain_with_inputs([
            "P1", "P2",
            "1", "f", "Dagger Slash", "", "A",  # P1 invalid number, letter, string, blank -> A
            "E",                                  # P2 -> E
        ] + QUICK_KO_EXIT)
        wrong_count = out.count("Wrong Input. A, B, C, D, or E only.")
        self.record(4, wrong_count >= 1, "Number input did not re-prompt")
        self.record(5, wrong_count >= 3, "Letter/string input did not re-prompt")
        self.record(6, wrong_count >= 4, "Blank enter input did not re-prompt")

    # --- CHECKPOINT #3: SAMPLE RUN #2 FLOW + DRAW + TRY AGAIN Y (Cases #7 - #13) ---
    def test_checkpoint_3_sample2_draw_and_replay_yes(self):
        out = run_plain_with_inputs([
            "Der Ewig", "Vlad",
            "B", "B",   # Case #7: N1 -> HP 60, EN 25
            "B", "B",   # Case #8: N2 -> HP 20, EN 0
            # Case #9: N3 -> forced skip, partial rest (+20 HP, +13 EN) -> HP 40, EN 13
            "A", "A",   # Case #10: N4 -> HP 30, EN 7
            "A", "A",   # Case #11: N5 -> HP 20, EN 1
            "B", "B",   # Case #12: N6 -> HP -20, EN 0 -> Draw!
            "Y",        # Case #13: Try again Yes -> resets without re-asking names
        ] + QUICK_KO_EXIT)
        self.record(7, "Health: 60\nEnergy: 25" in out, "Case #7 status mismatch")
        self.record(8, "Health: 20\nEnergy: 0" in out, "Case #8 status mismatch")
        c9 = (
            "can only rest partially" in out
            and "heals for 20 and replenishes 13 energy" in out
            and "Health: 40\nEnergy: 13" in out
        )
        self.record(9, c9, "Case #9 partial rest or N4 status mismatch")
        self.record(10, "Health: 30\nEnergy: 7" in out, "Case #10 status mismatch")
        self.record(11, "Health: 20\nEnergy: 1" in out, "Case #11 status mismatch")
        self.record(12, "Health: -20\nEnergy: 0" in out and "Draw!" in out, "Case #12 draw mismatch")
        c13 = out.count("Players, enter your names...") == 1 and "=== Night 1 ===" in out
        self.record(13, c13, "Case #13 did not reset cleanly or re-asked names")

    # --- CHECKPOINT #4: DRAIN LIFE FROM 0 HP + P2 WIN + TRY AGAIN Y (Cases #14 - #21) ---
    def test_checkpoint_4_drain_life_save_and_p2_win(self):
        out = run_plain_with_inputs([
            "P1", "P2",
            "B", "B",   # Case #14: N1 -> HP 60, EN 25
            "B", "B",   # Case #15: N2 -> HP 20, EN 0
            # Case #16: N3 -> forced skip, partial rest -> P1: 40 HP / 13 EN, P2: 40 HP / 13 EN
            "D", "B",   # Case #17: N4 -> P1: 40 - 40 + 10 = 10 HP, 0 EN; P2: 40 - 6 = 34 HP, 0 EN
            # Case #18: N5 -> both 0 EN forced skip -> status stays 10/0 and 34/0
            # Case #19: N6 -> forced skip, partial rest -> P1: 30 HP / 13 EN, P2: 54 HP / 13 EN
            "B", "B",   # Case #20: N7 -> P1: -10 HP / 0 EN, P2: 14 HP / 0 EN -> P2 wins!
            "Y",        # Case #21: Try again Yes
        ] + QUICK_KO_EXIT)
        self.record(14, "Health: 60\nEnergy: 25" in out, "Case #14 mismatch")
        self.record(15, "Health: 20\nEnergy: 0" in out, "Case #15 mismatch")
        self.record(16, "Health: 40\nEnergy: 13" in out, "Case #16 mismatch")
        self.record(17, "Health: 10\nEnergy: 0" in out and "Health: 34\nEnergy: 0" in out, "Case #17 Drain Life save mismatch")
        self.record(18, out.count("Health: 10\nEnergy: 0") >= 2, "Case #18 N6 status mismatch")
        self.record(19, "Health: 30\nEnergy: 13" in out and "Health: 54\nEnergy: 13" in out, "Case #19 N7 status mismatch")
        self.record(20, "Health: -10\nEnergy: 0" in out and "Player 2 P2 wins!" in out, "Case #20 P2 win mismatch")
        self.record(21, out.count("Players, enter your names...") == 1, "Case #21 replay reset mismatch")

    # --- CHECKPOINT #5: SINGLE PLAYER FORCED SKIP + TRY AGAIN N (Cases #22 - #26) ---
    def test_checkpoint_5_single_skip_and_no_replay(self):
        out = run_plain_with_inputs([
            "P1", "P2",
            "B", "B",   # Case #22: N1 -> 60/25 both
            "B", "A",   # Case #23: N2 -> P1: 50 HP / 0 EN; P2: 20 HP / 19 EN
            "B",        # Case #24: N3 -> P1 forced skip, P2 picks B -> partial rest -> P1: 30/13, P2: 40/13
            "B", "B",   # Case #25: N4 -> P1: -10/0, P2: 0/0 -> Draw!
            "N",        # Case #26: Exit
        ])
        self.record(22, "Health: 60\nEnergy: 25" in out, "Case #22 mismatch")
        self.record(23, "Health: 50\nEnergy: 0" in out and "Health: 20\nEnergy: 19" in out, "Case #23 mismatch")
        self.record(24, "Health: 30\nEnergy: 13" in out and "Health: 40\nEnergy: 13" in out, "Case #24 mismatch")
        self.record(25, "Health: -10\nEnergy: 0" in out and "Health: 0\nEnergy: 0" in out and "Draw!" in out, "Case #25 mismatch")
        self.record(26, "Would you like to Play Again?" in out, "Case #26 exit prompt mismatch")

    # --- CHECKPOINT #6: MIX OF PARTIAL AND FULL REST + HEALTH OVER 100 / ENERGY CAP 50 (Cases #27 - #29) ---
    def test_checkpoint_6_mixed_rest_uncapped_hp_capped_en(self):
        out = run_plain_with_inputs([
            "P1", "P2",
            "A", "E",   # Case #27: N1 -> P1: 100 HP / 44 EN; P2: 90 HP / 50 EN
            "B", "E",   # Case #28: N2 -> P1: 100 HP / 19 EN; P2: 50 HP / 50 EN
            "B", "E",   # Case #29: N3 -> P1: 100 HP / 0 EN (partial +20/+13 -> 120/13); P2: 10 HP / 50 EN (full +25/+20 -> 35/50)
            "B", "E",   # N4: P2 -> -30 HP -> P1 wins!
            "N",
        ])
        self.record(27, "Health: 100\nEnergy: 44" in out and "Health: 90\nEnergy: 50" in out, "Case #27 mismatch")
        self.record(28, "Health: 100\nEnergy: 19" in out and "Health: 50\nEnergy: 50" in out, "Case #28 mismatch")
        c29 = (
            "Player 1 P1 is too tired, and can only rest partially..." in out
            and "Player 2 P2 is able to have a complete rest." in out
            and "Health: 120\nEnergy: 13" in out
            and "Health: 35\nEnergy: 50" in out
        )
        self.record(29, c29, "Case #29 mixed rest / uncapped HP / capped EN mismatch")

    # --- CHECKPOINT #7: MOVE EFFECTS IN ISOLATION (Cases #30 - #36) ---
    def _round_after_n1(self, m1, m2):
        d = engine.Duel("P1", "P2")
        d.new_game()
        rep = d.play_round(m1, m2)
        return d, rep

    def test_checkpoint_7_moves_in_isolation(self):
        d30, _ = self._round_after_n1("A", "B")
        self.record(
            30,
            (d30.fighters[0].health, d30.fighters[0].energy) == (60, 44)
            and (d30.fighters[1].health, d30.fighters[1].energy) == (90, 25),
            "Attack vs Attack stats wrong",
        )

        d31, _ = self._round_after_n1("B", "C")
        self.record(
            31,
            (d31.fighters[0].health, d31.fighters[0].energy) == (100, 25)
            and (d31.fighters[1].health, d31.fighters[1].energy) == (100, 40),
            "Attack vs Dodge stats wrong",
        )

        d32, _ = self._round_after_n1("B", "D")
        self.record(
            32,
            (d32.fighters[0].health, d32.fighters[0].energy) == (94, 25)
            and (d32.fighters[1].health, d32.fighters[1].energy) == (70, 37),
            "Attack vs Drain Life stats wrong",
        )

        d33, _ = self._round_after_n1("A", "E")
        self.record(
            33,
            (d33.fighters[0].health, d33.fighters[0].energy) == (100, 44)
            and (d33.fighters[1].health, d33.fighters[1].energy) == (90, 50),
            "Attack vs Nothing stats wrong",
        )

        d34, _ = self._round_after_n1("C", "D")
        self.record(
            34,
            (d34.fighters[0].health, d34.fighters[0].energy) == (100, 40)
            and (d34.fighters[1].health, d34.fighters[1].energy) == (100, 37),
            "Dodge vs Drain Life should nullify damage AND cancel P2 heal",
        )

        d35, _ = self._round_after_n1("C", "E")
        self.record(
            35,
            (d35.fighters[0].health, d35.fighters[0].energy) == (100, 40)
            and (d35.fighters[1].health, d35.fighters[1].energy) == (100, 50),
            "Dodge vs Nothing stats wrong",
        )

        d36, _ = self._round_after_n1("D", "E")
        self.record(
            36,
            (d36.fighters[0].health, d36.fighters[0].energy) == (110, 37)
            and (d36.fighters[1].health, d36.fighters[1].energy) == (94, 50),
            "Drain Life vs Nothing stats wrong",
        )


def print_test_plan_summary(suite_result):
    print("\n" + "=" * 60)
    print("TEST PLAN AUTOMATED SUMMARY (CASES #1 - #36)")
    print("=" * 60)
    passed_cases = []
    failed_cases = []
    for case_id in range(1, 37):
        if case_id in TestVampireDuelTestPlan.results:
            ok, msg = TestVampireDuelTestPlan.results[case_id]
            status = "PASS" if ok else f"FAIL ({msg})"
            print(f"Case #{case_id:02d}: {status}")
            if ok:
                passed_cases.append(case_id)
            else:
                failed_cases.append(case_id)
        else:
            print(f"Case #{case_id:02d}: NOT RECORDED")
            failed_cases.append(case_id)
    print("-" * 60)
    print(f"Passed: {len(passed_cases)}/36 | Failed/Missing: {len(failed_cases)}/36")
    print("=" * 60)


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestVampireDuelTestPlan)
    runner = unittest.TextTestRunner(verbosity=1)
    res = runner.run(suite)
    print_test_plan_summary(res)