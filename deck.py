import random

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["♠", "♥", "♦", "♣"]
DECK = []


def draw():
    if not DECK:  # empty, so rebuild and shuffle
        DECK.extend((rank, suit) for rank in RANKS for suit in SUITS)
        random.shuffle(DECK)

    return DECK.pop()
