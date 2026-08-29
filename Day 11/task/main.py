import random
import art
print(art.logo)
def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)


def calculate_score(cards):
    if sum(cards)==21 and len(cards)==2:
        return 0
    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Game is draw"
    elif computer_score == 0:
        return ("User lost the game")
    elif user_score ==0:
        return ("User Wins!")
    elif user_score > 21:
        return ("User Loses the game")
    elif computer_score > 21:
        return ("Computer Loses the game")
    elif user_score > computer_score:
        return ("User won!")
    else:
        return ("Computer won!")

def playGame():
    user_cards = []
    computer_cards = []
    computerScore = -1
    userScore =-1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        userScore = calculate_score(user_cards)
        computerScore= calculate_score(computer_cards)
        print(f"User cards:{user_cards} and user scores : {userScore}\n")
        print(f"Computer's 1st card : {computer_cards[0]}")

        if userScore == 0 or computerScore==0 or userScore > 21:
            is_game_over = True
        else:
            user_choice = input("Do you want to draw another card ? [y/n] : ")
            if user_choice == "y":
                user_cards.append(deal_card())
            elif user_choice == "n":
                is_game_over = True

    while computerScore !=0 and computerScore <17:
        computer_cards.append(deal_card())
        computerScore = calculate_score(computer_cards)

    print(f"Final User cards:{user_cards} and user scores : {userScore}\n")
    print(f"Final Computer cards : {computer_cards}  and computer scores : {computerScore}\n")
    print(compare(userScore, computerScore))

while input("Do you want to play the game ? [y/n] :") == "y":
    print("\n" * 20)
    playGame()