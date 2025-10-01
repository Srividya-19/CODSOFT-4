import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def check_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        return "user"
    else:
        return "computer"

def play_game():
    user_score = 0
    computer_score = 0

    print("--- ROCK-PAPER-SCISSORS ---")
    print('''  Rules:
        Rock beats Scissors
        Scissors beat Paper
        Paper beats Rock\n''')

    while True:
        user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
        
        if user_choice not in ["rock", "paper", "scissors"]:
            print(" Invalid choice \n")
            continue

        computer_choice = get_computer_choice()
        print(f" You chose: {user_choice}")
        print(f" Computer chose: {computer_choice}")

        result = check_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a tie! ")
        elif result == "user":
            print("You win this round ")
            user_score += 1
        else:
            print("Computer wins this round ")
            computer_score += 1

        print(f" Score -> You: {user_score} | Computer: {computer_score}\n")

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("\nFinal Score:")
            print(f" You: {user_score}")
            print(f" Computer: {computer_score}")

            if user_score > computer_score:
                print(" Congratulations, You are the final winner! ")
            elif computer_score > user_score:
                print(" Computer is the final winner")
            else:
                print(" It's a tie ")

            print("Thanks for playing ")
            break

play_game()