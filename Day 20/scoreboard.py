from turtle import Turtle
from snake import Snake
ALIGNMENT = "center"
FONT=("Courier", 24, "normal")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = self.read_highscore_from_file()
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.update_scoreboard()
        self.hideturtle()

    def read_highscore_from_file(self):
        with open("/Users/shruthi.s/OneDrive - ascendion/Desktop/data1.txt",mode="r") as file:
            return file.read()

    def write_highscore_to_file(self):
        with open("/Users/shruthi.s/OneDrive - ascendion/Desktop/data1.txt", mode="w") as file:
            file.write(f"{self.high_score}")

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score : {self.score} High_score : {self.high_score}", align="center", font=FONT)

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def reset(self):
        if self.score > int(self.high_score):
            self.high_score = self.score
            self.write_highscore_to_file()
        self.score = 0
        self.update_scoreboard()
    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write(f"GameOver", align="center", font=FONT)

