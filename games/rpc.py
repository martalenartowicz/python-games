import random

def play():
    comp_points = 0
    player_points = 0
    chance = 0
    while chance < 6:
        player = input("enter r for rock, p for paper, s for scissors:")
        computer = random.choice(['r', 'p', 's'])
        if computer == 'r' and player == 'p':
            print("you win! computer chose rock!")
            player_points = player_points + 1
            chance += 1
        elif computer == 'r' and player == 's':
            print("you lose! computer chose rock!")
            comp_points = comp_points + 1
            chance += 1
        elif computer == 'p' and player == 'r':
            print("you lose! computer chose paper!")
            comp_points += 1
            chance += 1
        elif computer == 'p' and player == 's':
            print("you win! computer chose paper!")
            player_points += 1
            chance += 1
        elif computer == 's' and player == 'r':
            print("you win! computer chose scissors!")
            player_points += 1
            chance += 1
        elif computer == 's' and player == 'p':
             print("you lose! computer chose scissors!")
             comp_points += 1
             chance += 1
        else:
            print("it's a tie!")
            chance += 1
        print(f"computer points: {comp_points}, your points: {player_points}")
play()
