import hands
import actions

def print_cards(cards) -> None:
    rows = [""] * 5
    for rank, suit in cards:
        rows[0] += "┌─────┐ "
        rows[1] += f"│{rank:<2}   │ "
        rows[2] += f"│  {suit}  │ "
        rows[3] += f"│   {rank:>2}│ "
        rows[4] += "└─────┘ "
    print("\n".join(rows))


def get_valid_wager(player: hands.Player) -> int:
    while True:
        try:
            player.wager = int(
                input(f"How much would you like to wager? Your current balance is {player.balance}."))

            if player.wager > player.balance:
                print("Please enter a wager you can afford.")
                continue

            break

        except ValueError:
            print("Please enter an integer.")
            continue

    return player.wager


def main():
    player = hands.Player()
    dealer = hands.Dealer()

    print("--- Blackjack Simulator ---")

    while player.balance > 0: # while money left to play
        print(f"Your current balance is {player.balance}.")

        player.new_hand()
        dealer.new_hand()

        get_valid_wager(player)

        print_cards([dealer.cards[0], ("?", "?")])
        print(f"Dealer has {dealer.cards[0][0]} showing.")

        print_cards(player.cards)
        print(f"Your total is {player.total}.")

        blackjack, info = actions.settle_blackjack(player, dealer)

        if blackjack:
            print(info)

            continue

        if dealer.cards[0][0] == "A":
            print("Dealer has an Ace showing.")

        if actions.player_action(player):
            continue

        if not player.is_bust: 
            dealer.dealer_turn()
            print_cards(dealer.cards)
            if dealer.is_bust:
                print(f"Dealer bust with total {dealer.total}.")
            else:
                print(f"Dealer's total is {dealer.total}.")

        print(actions.settle(player, dealer))


if __name__ == "__main__":
    main()
