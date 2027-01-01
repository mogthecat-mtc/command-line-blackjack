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


def settle_insurance(player: hands.Player, dealer: hands.Dealer) -> None:
    if dealer.cards[1][0] == "10" or dealer.cards[1][0] == "J" or dealer.cards[1][0] == "Q" or dealer.cards[1][0] == "K":
        player.balance += player.wager
        print(f"You won insurance. Your new balance is {player.balance}.")
    else:
        player.balance -= player.wager / 2
        print(f"You lost insurance. Your new balance is {player.balance}.")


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

        if dealer.cards[0][0] == "A":
            print("Dealer has an Ace showing.")
            player.took_insurance = actions.player_insurance(player)

        if player.took_insurance:
            settle_insurance(player, dealer)
        else:
            blackjack, info = actions.settle_blackjack(player, dealer)

        if blackjack:
            print(dealer.cards)
            print(info)
            continue

        if actions.player_action(player): # player takes action
            continue

        if not player.is_bust: 
            dealer.dealer_turn()
            print_cards(dealer.cards)

            if dealer.is_bust:
                print(f"Dealer bust with total {dealer.total}.")
            else:
                print(f"Dealer's total is {dealer.total}.")

        print(actions.settle(player, dealer)) # settles the round


if __name__ == "__main__":
    main()
