import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissor"])

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "rock" and computer == "scissor") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissor" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def main():
    print("🎮 Rock Paper Scissor Game 🎮")
    user_score = 0
    computer_score = 0

    while True:
        user_choice = input("Enter rock, paper, or scissor (or 'quit' to stop): ").lower()

        if user_choice == "quit":
            break
        if user_choice not in ["rock", "paper", "scissor"]:
            print("Invalid choice! Try again.")
            continue

        computer_choice = get_computer_choice()

        print(f"🧍 You chose: {user_choice}")
        print(f"💻 Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        print("➡️", result)

        if "You win" in result:
            user_score += 1
        elif "Computer wins" in result:
            computer_score += 1

        print(f"📊 Score → You: {user_score} | Computer: {computer_score}")
        print("-" * 30)

    print("✨ Game Over! ✨")
    print(f"Final Score → You: {user_score} | Computer: {computer_score}")

if __name__ == "__main__":
    main()
