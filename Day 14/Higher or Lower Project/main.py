from random import randint
from game_data import data
import art

score = 0
result = True
def compare(user_input,a, b):
    if (a > b and user_input =="A") or (b > a and user_input == "B"):
        return True
    else:
        return False

print(art.logo)
lenOfList = len(data)
prev = randint(0, lenOfList -1)
prePerson = data[prev]
while(result):
    preFollowers = prePerson['follower_count']
    print(f"Compare A: {prePerson['name']}, a {prePerson['description']}, from {prePerson['country']}\n")
    print(art.vs)
    cur = randint(0, lenOfList -1)
    curPerson = data[cur]
    curFollowers = curPerson['follower_count']
    print(f"Compare A: {curPerson['name']}, a {curPerson['description']}, from {curPerson['country']}\n")
    user_input = input("Who has more followers? Type 'A' or 'B' :" )
    result = compare(user_input, preFollowers, curFollowers)
    if result == False:
        print(f"You Lost! your score is = {score}")
    else:
        score+=1
        print(f"You Won! your score is = {score}")
    prePerson = curPerson

