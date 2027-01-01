# command-line-blackjack

Video Demo: https://www.youtube.com/watch?v=xshuQmXB7Vo (depreciated)

A full game of blackjack implemented in the command line interface, with the full feature set of Blackjack (mostly). Programmed in Python.
You start with a balance of 1000 and play against the dealer until you quit or run out of money.

## How to run

1. Make sure you have Python 3.10 or newer. The game itself needs no extra libraries.
2. Download the code:
   ```
   git clone https://github.com/mogthecat/command-line-blackjack.git
   cd command-line-blackjack
   ```
3. Start the game:
   ```
   python project.py
   ```

> [!NOTE]
> On macOS and Linux, you may need to type `python3` instead of `python`.

4. Type a wager to be dealt a hand, or `q` to quit. You can only quit between rounds.



### Files

| File | What it is |
| --- | --- |
| `project.py` | Runs the simulator: takes a wager, plays each round and settles insurance, doubles and splits|
| `hands.py` | The `Hand`, `Player` and `Dealer` classes, which hold the cards, totals, balance and wager |
| `actions.py` | Draws the cards on screen, carries out the player's choices and works out who won |
| `deck.py` | Shuffles and deals the cards |
| `test_project.py` | Tests for the game |

### Actions

| Key | Action | When it is available |
| --- | --- | --- |
| 1 | Hit: take another card | Always |
| 2 | Stand: keep your hand | Always |
| 3 | Surrender: give up the hand and lose half your wager | First two cards, but not after a split |
| 4 | Double: double your wager and take exactly one more card | First two cards, including after a split |
| 5 | Split: turn your two cards into two hands, each with its own wager | First two cards with the same value, once per round |

Double and Split only appear if your balance covers the extra wager.

## Example

The start of a round where the player is dealt a pair of 8s and splits them:

```
Wager (balance 1000, q to quit): 100
┌─────┐ ┌─────┐
│6    │ │?    │
│  ♦  │ │  ?  │
│    6│ │    ?│
└─────┘ └─────┘
Dealer has 6 showing.
┌─────┐ ┌─────┐
│8    │ │8    │
│  ♠  │ │  ♥  │
│    8│ │    8│
└─────┘ └─────┘
Your total is 16.
What would you like to do?
1 - Hit
2 - Stand
3 - Surrender
4 - Double
5 - Split
Choice: 5
┌─────┐ ┌─────┐
│8    │ │3    │
│  ♠  │ │  ♣  │
│    8│ │    3│
└─────┘ └─────┘
You split. Your first hand's total is 11.
```

## Rules

- One deck continuous.
- The dealer stands on all 17s, including soft 17.

| Result | Payout |
| --- | --- |
| Win | 1:1 |
| Blackjack | 3:2 |
| Suited blackjack (both cards the same suit) | 2:1 |
| 21 after a split | 1:1 |
| Push (tie) | Wager returned |

> [!NOTE]
> Balances are whole numbers and always round down. E.g., surrendering a wager of 5 from a balance of 1000 leaves 997, not 997.5.

## How it works

`Player` and `Dealer` both inherit from `Hand`, so they share the code for drawing cards and adding up totals. `Player` adds a balance and a wager, and `Dealer` adds the rule for when to stop drawing.

Aces start as 11. If the total goes over 21, they are changed to 1 one at a time until it fits.

After a split, the second hand is stored separately along with its own wager. `swap_hands()` switches it with the first hand, so the same code can play and settle both.

## Tests

The tests use `pytest`:

```
pip install pytest
pytest test_project.py
```

They replace the deck and the keyboard input with fixed values, play whole rounds and check the final balance. One test also plays 10,000 random games to make sure that nothing crashes and the balance never goes below 0.

## Footnote

> [!WARNING]
> This repository is not planned on being maintained. It is just a place to upload my code. If there are any questions regarding code, setup, etc, I am happy to answer them. Otherwise, there will be few changes to this repository.
