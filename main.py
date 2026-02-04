import random

player_score = 0
computer_score = 0

print("Welcome to the Card Game!")
print("First to reach 10 points wins!")


while player_score < 10 and computer_score < 10:
    input("\n" + "Press Enter to play...")

    player_suit = random.choice(["♥️", "♦️", "♣️", "♠️"])
    player_card = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'])

    computer_suit = random.choice(["♥️", "♦️", "♣️", "♠️"])
    computer_card = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'])

    print("\n" + "Player card:", player_card, player_suit)
    print("Computer card:", computer_card, computer_suit)

    if player_card == 'J':
        player_rank = 11
    elif player_card == 'Q':
        player_rank = 12
    elif player_card == 'K':
        player_rank = 13
    elif player_card == 'A':
        player_rank = 14
    else:
        player_rank = player_card

    if computer_card == 'J':
        computer_rank = 11
    elif computer_card == 'Q':
        computer_rank = 12
    elif computer_card == 'K':
        computer_rank = 13
    elif computer_card == 'A':
        computer_rank = 14
    else:
        computer_rank = computer_card

    if player_rank > computer_rank:
        player_score += 1
        print("Player wins the round! (+1 point)")
    elif computer_rank > player_rank:
        computer_score += 1
        print("Computer wins the round! (+1 point)")
    else:
        print("Draw – no points awarded")

    print("\n" + "Score:" "\n" "Player:", player_score, ", Computer:", computer_score)


if player_score >= 10:
    print("\n" + "PLAYER WINS THE GAME!")
else:
    print("\n" + "COMPUTER WINS THE GAME!")