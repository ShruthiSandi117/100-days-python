import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

gameList = [rock, paper, scissors]
user_choice = int(input("Enter your choice 0. rock, 1. paper, 2.scissors:"))
print(gameList[user_choice])
system_choice = random.randint(0, 2)
print(gameList[system_choice])
if user_choice >2 or user_choice <0:
    print("Invalid choice")
elif user_choice == 2 and system_choice == 0:
    print("YOu Lose")
elif user_choice == 0 and system_choice == 2:
    print("You Win")
elif user_choice == system_choice:
    print("It's draw")
elif user_choice > system_choice:
    print("You Win")
elif user_choice < system_choice:
    print("You Lose")

