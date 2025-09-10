import pygame

coords = dict()


class Board:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.board = [[0] * width for _ in range(height)]
        self.left = 10
        self.top = 10
        self.cell_size = 30

    def render(self, window):
        move_x = self.left
        move_y = self.top
        begin_corner = self.left
        end_corner = self.cell_size
        for (n_y, row) in enumerate(self.board):
            for (n_x, cell) in enumerate(row):
                coords[(move_x, self.cell_size + move_x, move_y, self.cell_size + move_y)] = (n_x, n_y)
                pygame.draw.rect(window, (0, 0, 0), (move_x, move_y, self.cell_size, self.cell_size),
                                 width=1)
                move_x += self.cell_size
                begin_corner += self.cell_size
                end_corner += self.cell_size
            move_x = self.left
            move_y += self.cell_size
