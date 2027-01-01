import hands
import main


def print_cards(cards) -> None:
    rows = [""] * 5
    for rank, suit in cards:
        rows[0] += "┌─────┐ "
        rows[1] += f"│{rank:<2}   │ "
        rows[2] += f"│  {suit}  │ "
        rows[3] += f"│   {rank:>2}│ "
        rows[4] += "└─────┘ "
    print("\n".join(rows))


def player_action(player: hands.Player) -> bool: # True if player surrenders, False otherwise
    while player.total < 22:
        print("What would you like to do?")
        valid_actions, print_actions = player.action_space()
        print(*print_actions, sep="\n")  # unpacks the tuple

        choice = input("Choice: ")

        while choice not in valid_actions:
            print("Option not available.")
            choice = input("Choice: ")
        
        if choice == "1": # hit
            player.hit()
            print_cards(player.cards)
            print(f"You hit. Your total is {player.total}.")

        elif choice == "2": # stand
            print(f"You stood. Your total is {player.total}.")
            break

        elif choice == "3": # surrender
            player.balance -= player.wager / 2
            print(f"You surrendered. Your new balance is {player.balance}.")
            return True 

        elif choice == "4": # double
            player.wager *= 2
            player.hit()
            print_cards(player.cards)
            print(f"You doubled. Your total is {player.total}.")
            break
        
        elif choice == "5": # split
            player.split()
            print_cards(player.cards)
            print(f"You split. Your first hand's total is {player.total}.")
            
    return False  # player did not surrender


def settle_blackjack(player: hands.Player, dealer: hands.Dealer) -> tuple[bool, str | None]:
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
    if player.is_bust:
        player.balance -= player.wager
        return f"You bust and lose {player.wager}. Your new balance is {player.balance}."
    elif dealer.is_bust or player.total > dealer.total:
        player.balance += player.wager
        return f"You win {player.wager}, and your new balance is {player.balance}."
    elif player.total < dealer.total:
        player.balance -= player.wager
        return f"You lose {player.wager}, and your new balance is {player.balance}."
    else:
        return f"Push, and your balance is {player.balance}."


def player_insurance(player: hands.Player) -> bool:
    while True:

        if player.balance < player.wager * 1.5: # player wager + 1/2 wager for insurance
            print("You cannot afford insurance.")
            return False

        choice = input("Would you like to take insurance? (y/n): ").lower()

        if choice == "y":
            print(f"You took insurance for {player.wager / 2}.")
            return True

        elif choice == "n":
            print("You did not take insurance.")
            return False

        else:
            print("Invalid choice. Please enter 'y' or 'n'.")