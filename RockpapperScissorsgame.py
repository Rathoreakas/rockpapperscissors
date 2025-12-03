# Rock-Paper-Scissors (CLI) - Python 3
import random

OPTIONS = ["rock", "paper", "scissors"]  # ya "r", "p", "s" use kar sakte ho

def decide_winner(player, computer):
    if player == computer:
        return "tie"
    # rock beats scissors, scissors beats paper, paper beats rock
    wins = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }
    return "player" if wins[player] == computer else "computer"

def get_player_choice():
    while True:
        choice = input("Choose (rock/paper/scissors) or q to quit: ").strip().lower()
        if choice == "q":
            return "q"
        # allow short forms r/p/s too
        if choice in ("r", "p", "s"):
            mapping = {"r": "rock", "p": "paper", "s": "scissors"}
            return mapping[choice]
        if choice in OPTIONS:
            return choice
        print("Invalid choice — try again.")

def play_round():
    player = get_player_choice()
    if player == "q":
        return None  # signal to quit
    computer = random.choice(OPTIONS)
    result = decide_winner(player, computer)
    print(f"You chose: {player} | Computer chose: {computer}")
    if result == "tie":
        print("Result: It's a tie!")
    elif result == "player":
        print("Result: You win this round!")
    else:
        print("Result: Computer wins this round!")
    return result

def main():
    print("=== Rock-Paper-Scissors ===")
    player_score = 0
    computer_score = 0
    rounds_played = 0

    while True:
        res = play_round()
        if res is None:  # user chose to quit
            break
        rounds_played += 1
        if res == "player":
            player_score += 1
        elif res == "computer":
            computer_score += 1

        print(f"Score -> You: {player_score} | Computer: {computer_score} | Rounds: {rounds_played}\n")

    print("\nThanks for playing!")
    print(f"Final Score -> You: {player_score} | Computer: {computer_score} | Rounds: {rounds_played}")
    if player_score > computer_score:
        print("Overall: You won! 🎉")
    elif player_score < computer_score:
        print("Overall: Computer won. ☹️")
    else:
        print("Overall: It's a tie.")

if __name__ == "__main__":
    main()
