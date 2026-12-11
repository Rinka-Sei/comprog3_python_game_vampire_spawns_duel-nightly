# Test Plan: Dracula Spawns

## Test Plan Coverage

| Metric | Count |
|--------|-------|
| Pending | `=COUNTIF($H$12:H81,F3)` |
| Behaved as expected | `=COUNTIF($H$12:H82,F4)` |
| Diverted from flow, but behaved as expected from current state | `=COUNTIF($H$12:H83,F5)` |
| Unexpected behavior | `=COUNTIF($H$12:H84,F6)` |
| NORMALIZED SCORE | `=(G4+G5)/61*65` |

**TEST PLAN COVERAGE:** `="TEST PLAN COVERAGE (" & TEXT(SUM(G4:G6)/61*100,0) & "%)"`

> **Legend:**
> - Light gray cells are labels
> - Dark gray cells are also labels
> - Light yellow cells are given
> - Light orange cells are also given
> - Fill up the white boxed cells only

---

## CHECKPOINT #1: GAME START

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 1 | Game Instructions | Upon the start of the game, the initial instructions that informs the player how to play the game is displayed | N/A | The game starts and instructions on how to play the game is displayed | The game/program is able to run | Pending | |
| 2 | Player names and initial status | After displaying the game instructions, the game asks the players' character names | \<any name 1\><br>\<any name 2\> | After inputting P2's name, the battle sequence begins by displaying the each player's initial status. For example:<br><br>N1 / N1-R1<br><br>Player Status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 50<br><br>Player 2: \<any name 2\><br>- Health: 100<br>- Energy: 50 | Get P1 and P2 name | Pending | |
| | | | | | Display initial status | Pending | |
| 3 | Available moves | After displaying each player's initial status, the game must display the list of available moves that a player can do | N/A | A list of available moves that a player can do. For example:<br><br>Available Moves:<br>A. Dagger Slash (10 damage; energy: 6)<br>B. Vampiric Claws (40 damage; energy: 25)<br>C. Dodge: Bat Form (nullifies incoming attack; energy: 10)<br>D. Drain Life (deals 6 damage then heals self by 10; energy: 13)<br>E. Do nothing (energy: 0) | | Pending | |

---

## CHECKPOINT #2: INVALID PLAYER MOVE INPUT

> - This part is intended to be in the same execution run as the previous test case
> - Each succeeding test case is dependent on the previous one
> - If there is a failing test case, terminate the program and restart it for the next test case

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 4 | Invalid player move input | The game must continue to prompt the user when an invalid input is given: a number | \<any number\> | Prompt the user to provide an input again | | Pending | |
| 5 | Invalid player move input | The game must continue to prompt the user when an invalid input is given: not part of the options | \<any other letter from the alphabet; any string, for example, the move name\> | Prompt the user to provide an input again | | Pending | |
| 6 | Invalid player move input | The game must continue to prompt the user when an invalid input is given: no input | [just press enter] | Prompt the user to provide an input again | | Pending | |

---

## CHECKPOINT #3: GAME FLOW + DRAW RESULT (Sample Run #2) + TRY AGAIN (Y)

> - This part is intended to be in the same execution run as the previous test case
> - If it is not at N1 / N1-R1, restart the program so that you begin running this section at N1 / N1-R1
> - Each succeeding test case is dependent on the previous one
> - If there is a failing test case and the program is still running, mark it as unexpected behavior and proceed from there
> - If the failing test case results to the program crashing, mark the remaining test cases as unexpected behavior

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 7 | N1 / N1-R1 | Simulate Sample Run 2: N1 / N1-R1 | B<br>B | A display showing the updated player status. For example:<br><br>=====<br>N2 / N1-R2<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 60<br>- Energy: 25<br><br>Player 2: \<any name 2\><br>- Health: 60<br>- Energy: 25 | | Pending | |
| 8 | N2 / N1-R2 | Simulate Sample Run 2: N2 / N1-R2 | B<br>B | A display showing the updated player status. For example:<br><br>=====<br>N3 / N1-R3<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 20<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 20<br>- Energy: 0 | | Pending | |
| 9 | N3 / N1-R3<br><br>Forced turn skip, partial rest | Simulate Sample Run 2: N3 / N1-R3<br><br>Every 3 nights/rounds, the rest mechanic takes into effect.<br>- At this point, P1 and P2 has used up all their energy and can only partial rest | [no input from any player] | A display showing the rest updates and then the updated player status. For example:<br><br>=====<br>3 nights/rounds have passed. Both vampires shall rest...<br>- P1 is too tired and can only partially rest (+20 health, +13 energy)<br>- P2 is too tired and can only partially rest (+20 health, +13 energy)<br><br>=====<br>N4 / N2-R1<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 40<br>- Energy: 13<br><br>Player 2: \<any name 2\><br>- Health: 40<br>- Energy: 13 | Skipped getting input from P1 and P2 | Pending | |
| | | | | | P1 and P2 has partial rest | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 10 | N4 / N2-R1 | Simulate Sample Run 2: N4 / N2-R1 | A<br>A | A display showing the updated player status. For example:<br><br>=====<br>N5 / N2-R2<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 30<br>- Energy: 7<br><br>Player 2: \<any name 2\><br>- Health: 30<br>- Energy: 7 | | Pending | |
| 11 | N5 / N2-R2 | Simulate Sample Run 2: N5 / N2-R2 | A<br>A | A display showing the updated player status. For example:<br><br>=====<br>N6 / N2-R3<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 20<br>- Energy: 1<br><br>Player 2: \<any name 2\><br>- Health: 20<br>- Energy: 1 | | Pending | |
| 12 | N6 / N2-R3<br><br>Assessing draw before next round rest mechanic, battle sequence ends when player health < 0 | Simulate Sample Run 2: N6 / N2-R3<br><br>Game results (when a player gets knocked out) are assessed first before implementing the rest mechanic every 3 nights/rounds | B<br>B | A display showing the updated player status and game result. For example:<br><br>=====<br>Player status<br><br>Player 1: \<any name 1\><br>- Health: -20<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: -20<br>- Energy: 0<br><br>=====<br>It's a draw! | Diplayed the correct updated player status | Pending | |
| | | | | | Declared draw | Pending | |
| 13 | Try again (Yes) | Agree to try again. Player stats and night count resets. Name is not asked again. | Y | After displaying the results, prompt the players to try again. For example:<br><br>=====<br>It's a draw!<br><br>Would you like to try again? Y<br><br>P1 vs P2 fight!<br><br>=====<br>N1 / N1-R1<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 50<br><br>Player 2: \<any name 2\><br>- Health: 100<br>- Energy: 50 | Ask to try again | Pending | |
| | | | | | Display initial status of this next run<br>- Did not ask for player names<br>- Health, energy, and night/rounds are reset | Pending | |

---

## CHECKPOINT #4: GAME FLOW + DRAIN LIFE & 0 (ZERO) HEALTH EDGE CASE + PLAYER WIN + TRY AGAIN (Y)

> - This part is intended to be in the same execution run as the previous test case
> - If it is not at N1 / N1-R1, restart the program so that you begin running this section at N1 / N1-R1
> - Each succeeding test case is dependent on the previous one
> - If there is a failing test case and the program is still running, mark it as unexpected behavior and proceed from there
> - If the failing test case results to the program crashing, mark the remaining test cases as unexpected behavior

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 14 | N1 / N1-R1 | N1 / N1-R1 | B<br>B | A display showing the updated player status. For example:<br><br>=====<br>N2 / N1-R2<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 60<br>- Energy: 25<br><br>Player 2: \<any name 2\><br>- Health: 60<br>- Energy: 25 | | Pending | |
| 15 | N2 / N1-R2 | N2 / N1-R2 | B<br>B | A display showing the updated player status. For example:<br><br>=====<br>N3 / N1-R3<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 20<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 20<br>- Energy: 0 | | Pending | |
| 16 | N3 / N1-R3<br><br>Forced turn skip, partial rest | N3 / N1-R3<br><br>Every 3 nights/rounds, the rest mechanic takes into effect.<br>- At this point, P1 and P2 has used up all their energy and can only partial rest | [no input from any player] | A display showing the rest updates and then the updated player status. For example:<br><br>=====<br>3 nights/rounds have passed. Both vampires shall rest...<br>- P1 is too tired and can only partially rest (+20 health, +13 energy)<br>- P2 is too tired and can only partially rest (+20 health, +13 energy)<br><br>=====<br>N4 / N2-R1<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 40<br>- Energy: 13<br><br>Player 2: \<any name 2\><br>- Health: 40<br>- Energy: 13 | Skipped getting input from P1 and P2 | Pending | |
| | | | | | P1 and P2 has partial rest | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 17 | N4 / N2-R1<br><br>Drain Life vs. 0 (zero) health | P1 uses drain life (D)<br>P2 uses vampiric claws (B) | D<br>B | A display showing the updated player status. For example:<br><br>=====<br>N5 / N2-R2<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 10<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 34<br>- Energy: 0 | P1's health would reach 0 but use of Drain Life brings it up to 10 | Pending | |
| 18 | N5 / N2-R2<br><br>Forced turn skip | P1 and P2 does nothing (forced skip) | [no input from any player] | A display showing the updated player status. For example:<br><br>=====<br>N6 / N2-R3<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 10<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 34<br>- Energy: 0 | Skipped getting input from P1 and P2 | Pending | |
| | | | | | Diplayed the same player status | Pending | |
| 19 | N6 / N2-R3<br><br>Forced turn skip, partial rest | P1 and P2 does nothing (forced skip)<br><br>Every 3 nights/rounds, the rest mechanic takes into effect.<br>- At this point, P1 and P2 has used up all their energy and can only partial rest | [no input from any player] | A display showing the rest updates and then the updated player status. For example:<br><br>=====<br>3 nights/rounds have passed. Both vampires shall rest...<br>- P1 is too tired and can only partially rest (+20 health, +13 energy)<br>- P2 is too tired and can only partially rest (+20 health, +13 energy)<br><br>=====<br>N7 / N3-R1<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 30<br>- Energy: 13<br><br>Player 2: \<any name 2\><br>- Health: 54<br>- Energy: 13 | Skipped getting input from P1 and P2 | Pending | |
| | | | | | P1 and P2 has partial rest | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 20 | N7 / N3-R1<br><br>Assessing winner, battle sequence ends when player health < 0 | Assess game result | B<br>B | A display showing the updated player status. For example:<br><br>=====<br>Player status<br><br>Player 1: \<any name 1\><br>- Health: -10<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 14<br>- Energy: 0<br><br>=====<br>Player 2 \<any name 2\> wins! | Diplayed the correct updated player status | Pending | |
| | | | | | Declared P2 as winner | Pending | |
| 21 | Try again (Yes) | Agree to try again. Player stats and night count resets. Name is not asked again. | Y | After displaying the results, prompt the players to try again. For example:<br><br>=====<br>Player 2 \<any name 2\> wins!<br><br>Would you like to try again? Y<br><br>P1 vs P2 fight!<br><br>=====<br>N1 / N1-R1 status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 50<br><br>Player 2: \<any name 2\><br>- Health: 100<br>- Energy: 50 | Ask to try again | Pending | |
| | | | | | Display initial status of this next run<br>- Did not ask for player names<br>- Health, energy, and night/rounds are reset | Pending | |

---

## CHECKPOINT #5: GAME FLOW + ONLY 1 PLAYER HAS A FORCED TURN SKIP + TRY AGAIN (N)

> - This part is intended to be in the same execution run as the previous test case
> - If it is not at N1 / N1-R1, restart the program so that you begin running this section at N1 / N1-R1
> - Each succeeding test case is dependent on the previous one
> - If there is a failing test case and the program is still running, mark it as unexpected behavior and proceed from there
> - If the failing test case results to the program crashing, mark the remaining test cases as unexpected behavior

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 22 | N1 / N1-R1 | N1 / N1-R1 | B<br>B | A display showing the updated player status. For example:<br><br>=====<br>N2 / N1-R2<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 60<br>- Energy: 25<br><br>Player 2: \<any name 2\><br>- Health: 60<br>- Energy: 25 | | Pending | |
| 23 | N2 / N1-R2 | N2 / N1-R2 | B<br>A | A display showing the updated player status. For example:<br><br>=====<br>N3 / N1-R3<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 50<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 20<br>- Energy: 19 | | Pending | |
| 24 | N3 / N1-R3<br><br>Forced turn skip, partial rest | N3 / N1-R3<br><br>Every 3 nights/rounds, the rest mechanic takes into effect.<br>- At this point, P1 and P2 has used up all their energy and can only partial rest | [no input for P1, because forced skip]<br>B | A display showing the rest updates and then the updated player status. For example:<br><br>=====<br>3 nights/rounds have passed. Both vampires shall rest...<br>- P1 is too tired and can only partially rest (+20 health, +13 energy)<br>- P2 is too tired and can only partially rest (+20 health, +13 energy)<br><br>=====<br>N4 / N2-R1<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 30<br>- Energy: 13<br><br>Player 2: \<any name 2\><br>- Health: 40<br>- Energy: 13 | Skipped getting input from P1 only | Pending | |
| | | | | | P1 and P2 has partial rest | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 25 | N4 / N2-R1<br><br>Assessing draw before next round rest mechanic, battle sequence ends when player health <= 0 | Game results (when a player gets knocked out) are assessed first before implementing the rest mechanic every 3 nights/rounds | B<br>B | A display showing the updated player status and game result. For example:<br><br>=====<br>Player status<br><br>Player 1: \<any name 1\><br>- Health: -10<br>- Energy: 0<br><br>Player 2: \<any name 2\><br>- Health: 0<br>- Energy: 0<br><br>=====<br>It's a draw! | Diplayed the correct updated player status | Pending | |
| | | | | | Declared draw | Pending | |
| 26 | Try again (No) | Do not try again | N | After displaying the results, prompt the players to try again. For example:<br><br>=====<br>It's a draw!<br><br>Would you like to try again? N<br><br>[program terminates] | Ask to try again | Pending | |
| | | | | | The program terminates | Pending | |

---

## CHECKPOINT #6: GAME FLOW + MIX OF PARTIAL AND FULL REST

> - This part is intended to be new run. Restart the program so that you begin running this section at N1 / N1-R1
> - Each succeeding test case is dependent on the previous one
> - If there is a failing test case and the program is still running, mark it as unexpected behavior and proceed from there
> - If the failing test case results to the program crashing, mark the remaining test cases as unexpected behavior

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 27 | N1 / N1-R1 | P1 uses dagger slash (A)<br>P2 does nothing (E) | A<br>E | A display showing the move effects, followed by the updated player status. For example:<br><br>=====<br>N2 / N1-R2<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 44<br><br>Player 2: \<any name 2\><br>- Health: 90<br>- Energy: 50 | | Pending | |
| 28 | N2 / N1-R2 | P1 uses vampiric claws (B)<br>P2 does nothing (E) | B<br>E | A display showing the move effects, followed by the updated player status. For example:<br><br>=====<br>N3 / N1-R3<br><br>Player status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 19<br><br>Player 2: \<any name 2\><br>- Health: 50<br>- Energy: 50 | | Pending | |
| 29 | N3 / N1-R3<br><br>Partial and full rest | P1 uses vampiric claws (B)<br>P2 does nothing (E)<br><br>Every 3 nights/rounds, the rest mechanic takes into effect.<br>- At this point, P1 has used up all their energy and can only partial rest; whereas P2 can have a full rest<br>- P1 is at full health but there is no cap for health<br>- P2 is at full energy and energy can only be capped at 50 | B<br>E | A display showing the rest updates and then the updated player status. For example:<br><br>=====<br>3 nights/rounds have passed. Both vampires shall rest...<br>- P1 is too tired and can only partially rest (+20 health, +13 energy)<br>- P2 is able to have a complete rest (+25 health, +20 energy)<br><br>=====<br>N4 / N2-R1 status<br><br>Player 1: \<any name 1\><br>- Health: 120<br>- Energy: 13<br><br>Player 2: \<any name 2\><br>- Health: 35<br>- Energy: 50 | P1 has partial rest<br>- Health can go over 100 | Pending | |
| | | | | | P2 has full rest<br>- Energy is capped at 50 | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |

---

## CHECKPOINT #7: MOVE EFFECTS IN ISOLATION

> - Each test case in part is intended to be new run.
> - Terminate and restart the program so that you begin running each test case at N1 / N1-R1

| Case # | Test Subject | Test Description | Input | Expected Output Description | Expected Behavior Checklist | Status | Notes / Comments |
|--------|--------------|------------------|-------|---------------------------|---------------------------|--------|------------------|
| 30 | Attack vs Attack | Test if the moves deal the correct damage on their respective targets and expends the correct amount of energy from the player. | A<br>B | A display showing the move effects, followed by the updated player status. For example:<br><br>P1 uses dagger slash!<br>> -6 energy to P1<br>> -10 health to P2<br><br>P2 uses vampiric claws!<br>> -25 energy to P2<br>> -40 health to P1<br><br>=====<br>N2 / N1-R2 status<br><br>Player 1: \<any name 1\><br>- Health: 60<br>- Energy: 44<br><br>Player 2: \<any name 2\><br>- Health: 90<br>- Energy: 25 | Displayed correct move effects between the two players | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 31 | Attack vs Dodge | Test if the damage is nullified but both players expended energy | B<br>C | A display showing the move effects, followed by the updated player status. For example:<br><br>P1 uses vampiric claws!<br>> -25 energy to P1<br>> -0 health to P2<br><br>P2 dodges!<br>> -10 energy to P2<br>> negates any incoming damage<br><br>=====<br>N2 / N1-R2 status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 25<br><br>Player 2: \<any name 2\><br>- Health: 100<br>- Energy: 40 | Displayed correct move effects between the two players<br>- P2 did not take any damage | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 32 | Attack vs Drain Life | Test if the moves deal the correct damage on their respective targets and expends the correct amount of energy from the player. P2 must heal by 10. | B<br>D | A display showing the move effects, followed by the updated player status. For example:<br><br>P1 uses vampiric claws!<br>> -25 energy to P1<br>> -40 health to P2<br><br>P2 uses drain life!<br>> -13 energy to P2<br>> -6 health to P1<br>> +10 health to P2<br><br>=====<br>N2 / N1-R2 status<br><br>Player 1: \<any name 1\><br>- Health: 94<br>- Energy: 25<br><br>Player 2: \<any name 2\><br>- Health: 70<br>- Energy: 37 | Displayed correct move effects between the two players | Pending | |
| | | | | | Diplayed the correct updated player status<br>- P2 healed | Pending | |
| 33 | Attack vs Nothing | Test if the moves deal the correct damage on their respective targets and expends the correct amount of energy from the player. | A<br>E | A display showing the move effects, followed by the updated player status. For example:<br><br>P1 uses dagger slash!<br>> -6 energy to P1<br>> -10 health to P2<br><br>P2 does nothing...<br>> -0 energy to P2<br><br>=====<br>N2 / N1-R2 status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 44<br><br>Player 2: \<any name 2\><br>- Health: 90<br>- Energy: 50 | Displayed correct move effects between the two players | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 34 | Dodge vs Drain Life | Test if the damage is nullified, the healing is cancelled, but both players expended energy | C<br>D | A display showing the move effects, followed by the updated player status. For example:<br><br>P1 dodges!<br>> -10 energy to P1<br>> negates any incoming damage<br><br>P2 uses drain life!<br>> -13 energy to P2<br>> -0 health to P1<br>> +0 health to P2<br><br>=====<br>N2 / N1-R2 status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 40<br><br>Player 2: \<any name 2\><br>- Health: 100<br>- Energy: 37 | Displayed correct move effects between the two players<br>- P1 did not take any damage<br>- P2 did not heal | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 35 | Dodge vs Nothing | Test if the moves expends the correct amount of energy from the players | C<br>E | A display showing the move effects, followed by the updated player status. For example:<br><br>P1 dodges!<br>> -10 energy to P1<br>> negates any incoming damage<br><br>P2 does nothing...<br>> -0 energy to P2<br><br>=====<br>N2 / N1-R2 status<br><br>Player 1: \<any name 1\><br>- Health: 100<br>- Energy: 40<br><br>Player 2: \<any name 2\><br>- Health: 100<br>- Energy: 50 | Displayed correct move effects between the two players | Pending | |
| | | | | | Diplayed the correct updated player status | Pending | |
| 36 | Drain Life vs Nothing | Test if the moves deal the correct damage on their respective targets and expends the correct amount of energy from the player. P1 must heal by 10 | D<br>E | | Displayed correct move effects between the two players | Pending | |
| | | | | | Diplayed the correct updated player status<br>- P1 healed | Pending | |