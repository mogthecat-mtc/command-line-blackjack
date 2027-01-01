import random
import pytest
import deck
import hands
import project


# Plays with fixed cards and typed inputs, then quits. Returns the final balance.
# Card order: player, player, dealer, dealer, then any extra cards.
def play(monkeypatch, cards, inputs):
    cards = ["2"] * 4 + cards.split() + ["2"] * 4  # the game also deals 4 cards at the start and end
    inputs = inputs.split() + ["q"]

    monkeypatch.setattr(deck, "draw", lambda: (cards.pop(0), "♠"))
    monkeypatch.setattr("builtins.input", lambda prompt: inputs.pop(0))

    with pytest.raises(SystemExit):  # "q" quits the game
        project.main()

    return project.player.balance


def test_get_valid_wager(monkeypatch):
    inputs = ["-5", "abc", "5000", "100"]  # only the last one is valid
    monkeypatch.setattr("builtins.input", lambda prompt: inputs.pop(0))
    assert project.get_valid_wager(hands.Player()) == 100


# 1 = hit, 2 = stand, 3 = surrender, 4 = double, 5 = split
def test_rounds(monkeypatch):
    assert play(monkeypatch, "K Q K 7", "100 2") == 1100      # stand and win
    assert play(monkeypatch, "K 8 K 9", "100 2") == 900       # stand and lose
    assert play(monkeypatch, "K 8 K 8", "100 2") == 1000      # push
    assert play(monkeypatch, "K 6 K 7 K", "100 1") == 900     # hit and bust
    assert play(monkeypatch, "K 8 K 6 K", "100 2") == 1100    # dealer busts
    assert play(monkeypatch, "K 6 K 7", "100 3") == 950       # surrender
    assert play(monkeypatch, "5 6 K 7 K", "100 4") == 1200    # double and win
    assert play(monkeypatch, "A K K 7", "100") == 1200        # suited blackjack
    assert play(monkeypatch, "A 6 K 7 K", "100 1 2") == 1000  # ace counts as 1 after hitting, push


def test_insurance(monkeypatch):
    assert play(monkeypatch, "K 8 A K", "100 y") == 1000      # dealer has blackjack
    assert play(monkeypatch, "K 8 A K", "100 n") == 900       # dealer has blackjack, not insured
    assert play(monkeypatch, "K Q A 7", "100 y 2") == 1050    # insurance lost, round won


# After a split, the second hand gets its new card first.
def test_split(monkeypatch):
    assert play(monkeypatch, "8 8 K 7 K Q", "100 5 2 2") == 1200      # win both
    assert play(monkeypatch, "8 8 K 8 9 A", "100 5 2 2") == 1000      # win one, lose one
    assert play(monkeypatch, "8 8 K 7 7 7 K K", "100 5 1 1") == 800   # both bust
    assert play(monkeypatch, "8 8 K 6 K 7 K 5", "100 5 1 2") == 800   # first busts, dealer still plays
    assert play(monkeypatch, "8 8 K 6 7 K K 5", "100 5 2 1") == 800   # second busts, dealer still plays
    assert play(monkeypatch, "8 8 K 7 3 3 K K", "100 5 4 4") == 1400  # double both
    assert play(monkeypatch, "K Q K 7 K Q", "100 5 2 2") == 1200      # different ranks, same value


# Types random things for 10,000 games, to check that nothing crashes.
def test_random_games(monkeypatch):
    choices = ["1", "2", "3", "4", "5", "y", "n", "100", "500", "q"]
    monkeypatch.setattr("builtins.input", lambda prompt: random.choice(choices))

    for _ in range(10000):
        try:
            project.main()
        except SystemExit:
            pass
        assert project.player.balance >= 0