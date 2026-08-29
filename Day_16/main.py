# From Day 16 onwards, you will be creating your own PyCharm projects from scratch.
# Instead of using templates that I have created for you.
# It will be another step in your journey as a developer!
# But don't worry, I will explain how to do everything in the video tutorials on Udemy.

# from turtle import Turtle, Screen
# timmy = Turtle()
# scr = Screen()
#
# timmy.shape("turtle")
# timmy.color("blue")
# timmy.forward(100)
#print(timmy)
#print(scr.canvheight)
#scr.exitonclick()

from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Pokemon", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Electric", "Water", "Fire"])
table.align["Pokemon"] ='l'
table.align["Type"]='l'
print(table)