from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.hideturtle()
        self.update_scoreboard(0)

    def update_scoreboard(self, score):
        self.clear()
        self.write(arg=f"Score: {score}", align=ALIGNMENT, font=FONT)

