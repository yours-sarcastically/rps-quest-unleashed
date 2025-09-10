import random

def collect_input() -> str:
    print("\nYou have been challenged to a duel, mortal! I, MasterRock, will be the judge of your fate!")
    return input("Choose your weapon wisely! (Rock, Paper, Scissors): ").lower().replace("r", "rock").replace("p", "paper").replace("s", "scissors")

def generate_cpu() -> str:
    return random.choice(["rock", "paper", "scissors"])

def decide_winner(user: str, cpu: str) -> str:
    if user == cpu:
        return "draw"
    elif (user == "rock" and cpu == "scissors") or \
         (user == "paper" and cpu == "rock") or \
         (user == "scissors" and cpu == "paper"):
        return "win"
    else:
        return "lose"

player_move = collect_input()
computer_move = generate_cpu()
result = decide_winner(player_move, computer_move)

print(f"\nYou chose: {player_move.upper()}")
print(f"MasterRock chose: {computer_move.upper()}\n")

if result == "win":
    print("You are a worthy opponent, mortal! You can pass through!")
elif result == "lose":
    print("You have been defeated, mortal! You shall be banished to the void!")
else:
    print("You might be a worthy opponent after all, mortal!")