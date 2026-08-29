# from turtle import Turtle, Screen
# turtle_obj= Turtle()
# turtle_obj.shape("turtle")
# turtle_obj.color("Red")
# for i in range(4):
#     turtle_obj.forward(100)
#     turtle_obj.left(90)
#
# screen = Screen()
# screen.exitonclick()

import turtle as t
import random

t.colormode(255)
def randomColors():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

tim = t.Turtle()
tim.speed("fastest")
#draw random color circle:
def draw_spiralgraph(size_of_gap):
    for _ in range(int(360/size_of_gap)):
        tim.color(randomColors())
        tim.circle(100)
        tim.setheading(tim.heading()+size_of_gap)

draw_spiralgraph(5)


#move forward with random colors:
#colours = ['CornflowerBlue', 'DarkOrchid', "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]
# directions = [0, 90, 180, 270]
# tim.speed("fastest")
# #tim.shapesize(10)
# tim.pensize(10)
#
# for _ in range(200):
#     tim.color(randomColors())
#     tim.forward(38)
#     tim.setheading(random.choice(directions))

screen = t.Screen()
screen.exitonclick()



