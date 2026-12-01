from turtle import Turtle

class Tiles(Turtle):

    def __init__(self, x_pos,y_pos, value):
        super().__init__()
        self.shape("square")
        self.penup()
        self.shapesize(stretch_len=6, stretch_wid=6)
        self.color("white", "grey")
        self.speed("fastest")
        self.value = value
        self.add_tiles(x_pos, y_pos)

    def add_tiles(self, x_pos, y_pos):
        self.goto(x_pos, y_pos)
        self.stamp()
        self.hideturtle()

    def update_tile(self):
        self.clear()
        self.write(self.value, align="center", font=("Arial", 24, "bold"))

    def merge_tile(self, tile):
        self.value += tile.value
