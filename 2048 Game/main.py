from turtle import Screen
from board import Board
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("2048 Game")
screen.tracer(0)
scoreboard = Scoreboard()
board = Board(scoreboard)
board.add_random_tile()
board.add_random_tile()

# board.tile_list[0][0].value = 4
# board.tile_list[1][0].value = 4
# board.tile_list[2][0].value = 4
# board.tile_list[3][0].value = 4


print(board.score)
screen.listen()
screen.onkey(board.move_up, "Up")
screen.onkey(board.move_down, "Down")
screen.onkey(board.move_left, "Left")
screen.onkey(board.move_right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    if board.score == 2048:
        print("Congratulations! You win!")
screen.exitonclick()