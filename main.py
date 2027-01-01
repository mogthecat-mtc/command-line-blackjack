import hands


def print_cards(cards):
    rows = [""] * 5
    for rank, suit in cards:
        rows[0] += "┌─────┐ "
        rows[1] += f"│{rank:<2}   │ "
        rows[2] += f"│  {suit}  │ "
        rows[3] += f"│   {rank:>2}│ "
        rows[4] += "└─────┘ "
    print("\n".join(rows))


def blackjack_check(player: hands.Player, dealer: hands.Dealer) -> tuple:
    if player.total == 21 and dealer.total == 21:
        return True, "Both players have 21. Tie."

    elif player.total == 21:
        if player.suits_equal:
            player.balance += 2 * player.wager
            return True, "You got a suited blackjack!"
        else:
            player.balance += 1.5 * player.wager
            return True, "You got a blackjack!"

    elif dealer.total == 21:
        player.balance -= player.wager
        return True, "Dealer has 21."

    else:
        return False, None

def settle(player: hands.Player, dealer: hands.Dealer) -> str:

def main():
    player = hands.Player()
    dealer = hands.Dealer()

    print("--- Blackjack Simulator ---")

    while player.balance > 0:

        player.new_hand()
        dealer.new_hand()

        try:
            player.wager = int(
                input(f"How much would you like to wager? Your current balance is {player.balance}."))

            if player.wager > player.balance:
                print("Please enter a wager you can afford.")
                continue

        except ValueError:
            print("Please enter an integer.")
            continue

        print_cards([dealer.cards[0], ("?", "?")])
        print(f"Dealer has {dealer.cards[0][0]} showing.")

        print_cards(player.cards)
        print(f"Your total is {player.total}.")

        blackjack, detail = blackjack_check(player, dealer)

        if blackjack:
            print(detail)
            continue

        while player.total < 22: # can still action on 21
            print("What would you like to do?")
            print(*player.action_space(), sep="\n")  # unpacks the tuple

            choice = input("Choice: ")

            if choice == "1":
                player.hit()
                print_cards(player.cards)
                print(f"Your total is {player.total}.")
            elif choice == "2":
                break
            elif choice == "3":
                player.hit()
                print_cards(player.cards)
                print(f"Your total is {player.total}.")
                break
            else:
                print("Option not available.")  # add ability to split?

        if not player.is_bust: 
            dealer.dealer_turn()
            print_cards(dealer.cards)
            print(f"Dealer's total is {dealer.total}.")


if __name__ == "__main__":
    main()
