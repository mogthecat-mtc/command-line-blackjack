import deck


def card_to_value(card) -> int:
    if card[0] == "J" or card[0] == "Q" or card[0] == "K":
        return 10
    elif card[0] == "A":
        return 11
    else:
        return int(card[0])


class Hand:
    def __init__(self) -> None:
        self.new_hand()

    def new_hand(self) -> None:
        self.cards = [deck.draw(), deck.draw()]

    def hit(self) -> None:
        self.cards.append(deck.draw())

    @property
    def total(self) -> int:  # returns hand total
        total = sum(card_to_value(card) for card in self.cards)
        aces = sum(card[0] == "A" for card in self.cards)

        while total > 21 and aces:
            total -= 10  # count an ace as 1 instead of 11
            aces -= 1

        return total

    @property
    def is_bust(self) -> bool:
        return self.total > 21  # True if busted, False otherwise.

    @property
    def counts_equal(self) -> bool:
        # True if value of first two cards are equal, False otherwise.
        return card_to_value(self.cards[0]) == card_to_value(self.cards[1])

    @property
    def suits_equal(self) -> bool:
        # True if suits of first two cards are equal, False otherwise.
        return self.cards[0][1] == self.cards[1][1]


class Player(Hand):
    def __init__(self) -> None:
        super().__init__()
        self._balance = 1000
        self._wager = 0

    def new_hand(self) -> None:
        super().new_hand()
        self.split_cards = []  # second hand, empty unless the player splits
        self.split_wager = 0

    def split(self) -> None:
        self.split_cards = [self.cards.pop(), deck.draw()]
        self.split_wager = self.wager
        self.hit()

    def swap_hands(self) -> None:  # switches between the first and second hand
        self.cards, self.split_cards = self.split_cards, self.cards
        self.wager, self.split_wager = self.split_wager, self.wager

    def action_space(self) -> tuple[tuple[str, ...], tuple[str, ...]]:
        if len(self.cards) == 2:
            if self.split_cards:                # already split, so no surrender or second split
                if self.split_wager + self.wager * 2 > self.balance:
                    return ("1", "2"), ("1 - Hit", "2 - Stand")
                return ("1", "2", "4"), ("1 - Hit", "2 - Stand", "4 - Double")
            
            elif self.wager * 2 > self.balance: # cannot double nor split regardless of cards
                return ("1", "2", "3"), ("1 - Hit", "2 - Stand", "3 - Surrender")
            
            elif super().counts_equal:          # can cards be split
                return ("1", "2", "3", "4", "5"), ("1 - Hit", "2 - Stand", "3 - Surrender", "4 - Double", "5 - Split")
            
            else:                               # standard action space for first two cards
                return ("1", "2", "3", "4"), ("1 - Hit", "2 - Stand", "3 - Surrender", "4 - Double")
            
        else:                                   # action space for after drawn cards
            return ("1", "2"), ("1 - Hit", "2 - Stand")

    @property
    def wager(self) -> int:
        return self._wager

    @wager.setter
    def wager(self, value) -> None:
        try:
            int_value = int(value)
        except ValueError:
            raise ValueError("Wager must be an integer.")
        if int_value <= 0:
            raise ValueError("Wager must be positive.")
        
        self._wager = int_value

    @property
    def balance(self) -> int:
        return self._balance

    @balance.setter
    def balance(self, value) -> None:
        try:
            int_value = int(value)
        except ValueError:
            raise ValueError("Balance must be an integer.")
        if int_value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = int_value


class Dealer(Hand):
    def dealer_turn(self) -> None:
        while self.total < 17:
            self.hit()
