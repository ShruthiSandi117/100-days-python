from turtle import Turtle, Screen
import random

from numpy.lib.recfunctions import flatten_descr

#tim = Turtle(shape="turtle")
screen = Screen()

'''def move_forward():
    tim.forward(10)

def move_backward():
    tim.backward(10)

def turn_left():
    new_heading = tim.heading() + 10
    tim.setheading(new_heading)

def turn_right():
    new_heading = tim.heading() -10
    tim.setheading(new_heading)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

screen.listen()
screen.onkey(move_forward, "w")
screen.onkey(move_backward, "s")
screen.onkey(turn_left, "a")
screen.onkey(turn_right, "d")
screen.onkey(clear, "c")'''


screen.setup(500, 400)
user_bet = screen.textinput(title="Turtle Race ",prompt="Choose the turtle color")
list_color = ["red", "orange", "yellow", "green", "blue", "purple"]

y = [-70, -40, -10, 20, 50, 80]
x = -230
turtle_list = []
for index in range(6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(list_color[index])
    new_turtle.goto(x=x, y= y[index])
    turtle_list.append(new_turtle)


game_on = False
if user_bet:
    game_on = True

while game_on:
    for turtle in turtle_list:
        distance = random.randint(0, 10)
        turtle.forward(distance)
        if turtle.xcor() > 230:
            game_on = False
            winning_turtle = turtle.pencolor()
            if winning_turtle == user_bet:
                print(f"You win! the winning turtle is {winning_turtle}")
            else:
                print(f"You lose! the winning turtle is {winning_turtle}")






screen.exitonclick()