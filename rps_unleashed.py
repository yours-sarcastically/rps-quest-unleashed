import random

def collect_input() -> str:
    print("\nYou have been challenged to a duel, mortal! I, MasterRock, will be the judge of your fate!")
    return input("Choose your weapon wisely! (Rock, Paper, Scissors): ").lower().replace("r", "rock").replace("p", "paper").replace("s", "scissors")

def generate_cpu() -> str:
    return random.choice(["rock", "paper", "scissors"])

def decide_winner(user: str, cpu: str) -> str:
    if random.randint(1, 3) == 1:
        return "dynamite"
    if user == cpu:
        return "draw"
    elif (user == "rock" and cpu == "scissors") or \
         (user == "paper" and cpu == "rock") or \
         (user == "scissors" and cpu == "paper"):
        return "win"
    else:
        return "lose"

def play_again() -> bool:
    answer = input("\nDo you dare to challenge me once more? (y/n): ").lower()
    if answer == 'y' or answer == 'yes':
        return True
    else:
        print("\nCowardice does not suit you, mortal.")
        return False

while True:
    player_move = collect_input()
    computer_move = generate_cpu()
    result = decide_winner(player_move, computer_move)

    print(f"\nYou chose: {player_move.upper()}")
    
    if result == "dynamite":
        print("...but the universe intervenes! You now wield DYNAMITE!")

    print(f"MasterRock chose: {computer_move.upper()}\n")

    if result == "dynamite":
        print("MasterRock is no match for you! The prayers of millions have been answered!")
    elif result == "win":
        print("You are a worthy opponent, mortal! You can pass through!")
    elif result == "lose":
        print("You have been defeated, mortal! You shall be banished to the void!")
    else:
        print("You might be a worthy opponent after all, mortal!")

    if not play_again():
        break