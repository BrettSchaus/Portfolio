from turtle import Turtle
from tiles import Tiles
import random

class Board(Turtle):

    def __init__(self, scoreboard):
        super().__init__()
        self.tile_list = []
        self.temp_list = []
        self.create_board()
        self.scoreboard = scoreboard
        self.writer = Turtle()
        self.writer.penup()
        self.writer.pencolor("white")
        self.writer.speed("fastest")
        self.writer.hideturtle()
        self.score = 0
        self.won = False

    def create_board(self):
        y_pos = 180
        value = 0
        for i in range(0,4):
            x_pos = -192.5
            self.temp_list = []
            for j in range(0,4):
                tile = Tiles(x_pos, y_pos, value)
                x_pos += 125
                self.temp_list.append(tile)
            y_pos += -125
            self.tile_list.append(self.temp_list)

    def check_empty_tiles(self):
        empty_tiles = []
        for row in self.tile_list:
            for tile in row:
                if tile.value == 0:
                    empty_tiles.append(tile)
        return empty_tiles

    def add_random_tile(self):
        empty_tiles = self.check_empty_tiles()
        if not empty_tiles:
            self.writer.goto(0,0)
            self.writer.write("GAME OVER! You lose!", align="center", font=("Arial", 24, "bold"))
            return False
        else:
            chosen_tile1 = random.choice(empty_tiles)
            chosen_tile1.value = random.choices([2, 4], weights=[90, 10])[0]
            self.display_tile_value(chosen_tile1)
            empty_tiles.remove(chosen_tile1)
            self.hideturtle()
            return True

    def display_tile_value(self, tile):
        self.writer.goto(tile.xcor(), tile.ycor() - 18)
        self.writer.write(tile.value, align="center", font=("Arial", 24, "bold"))

    def move_vertical(self, direction):
        for column in range(4):
            numbered_tiles = []
            for row in range((1 - direction) * 1.5, (5 * direction + 3) // 2, direction):
                tile = self.tile_list[row][column]
                if tile.value != 0:
                    numbered_tiles.append(tile.value)
            self.merge_tiles(numbered_tiles)
            for i, value in enumerate(numbered_tiles):
                self.tile_list[(1 - direction) * 1.5 + direction * i][column].value = value
            for i in range(len(numbered_tiles), 4):
                self.tile_list[(1 - direction) * 1.5 + direction * i][column].value = 0

    def move_up(self):
        self.move_vertical(1)
        self.finish_move()

    def move_down(self):
        self.move_vertical(-1)
        self.finish_move()

    def move_left(self):
        for row in range(4):
            numbered_tiles = []
            for column in range(4):
                tile = self.tile_list[row][column]
                if tile.value != 0:
                    numbered_tiles.append(tile.value)
            self.merge_tiles(numbered_tiles)
            for i, value in enumerate(numbered_tiles):
                self.tile_list[row][i].value = value
            for i in range(len(numbered_tiles), 4):
                self.tile_list[row][i].value = 0

        self.finish_move()

    def move_right(self):
        for row in range(4):
            numbered_tiles = []
            for column in range(3, -1, -1):
                tile = self.tile_list[row][column]
                if tile.value != 0:
                    numbered_tiles.append(tile.value)
            self.merge_tiles(numbered_tiles)
            for i, value in enumerate(numbered_tiles):
                self.tile_list[row][3 - i].value = value
            for i in range(len(numbered_tiles), 4):
                self.tile_list[row][3 - i].value = 0
        self.finish_move()


    def refresh_board(self):
        self.writer.clear()
        for row in self.tile_list:
            for tile in row:
                if tile.value != 0:
                    self.display_tile_value(tile)

    def check_tiles(self):
        for row in self.tile_list:
            for tile in row:
                if tile.value == 8 and not self.won:
                    self.won = True
                    self.writer.goto(0, -290)
                    self.writer.write("YOU WIN! Good job!", align="center", font=("Arial", 24, "bold"))

    def merge_tiles(self, numbered_tiles):
        i = 0
        while i < len(numbered_tiles) - 1:
            if numbered_tiles[i] == numbered_tiles[i + 1]:
                numbered_tiles[i] += numbered_tiles[i]
                self.score += numbered_tiles[i]
                self.scoreboard.update_scoreboard(self.score)
                numbered_tiles.pop(i + 1)
                i += 1
            else:
                i += 1

    def finish_move(self):
        result = self.add_random_tile()
        if result:
            self.refresh_board()
        self.check_tiles()