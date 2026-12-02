'''Create a simple rock-paper-scissors game'''

import random

def play_rps():
    choices = ['rock', 'paper', 'scissors']
    beats = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}
    tries = 0
    player_wins = 0
    computer_wins = 0

    while True:
        user_choice = input(
            "Enter rock, paper, or scissors (or r, p, s): "
        ).strip().lower()
        user_choice = {'r': 'rock', 'p': 'paper', 's': 'scissors'}.get(
            user_choice, user_choice
        )

        if user_choice not in choices:
            print("Invalid choice. Please try again.")
            continue

        tries += 1
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a tie!")
        elif beats[user_choice] == computer_choice:
            player_wins += 1
            print("You win!")
        else:
            computer_wins += 1
            print("Computer wins!")

        print(
            f"Scoreboard: tries: {tries} | player wins: {player_wins} | "
            f"computer wins: {computer_wins}"
        )

        if input("Play again? (y/n): ").strip().lower() not in ('y', 'yes'):
            break

    print("\nFinal scoreboard:")
    print(f"Tries: {tries}")
    print(f"Player wins: {player_wins}")
    print(f"Computer wins: {computer_wins}")


if __name__ == "__main__":
    play_rps()