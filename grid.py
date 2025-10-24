import pygame
from colors import Colors
import time

class Grid:
    #Sätter upp värdena för griden
    def __init__(self):
        self.num_rows = 20
        self.num_cols = 10
        self.cell_size = 30
        self.grid = [[0 for j in range(self.num_cols)] for i in range(self.num_rows)]
        self.colors = Colors.get_cell_colors()
        self.full_lines = []

    # Sätter in blocket i griden med korresponderande färgvärden
    def place_block_in_grid(self, block):
        for position in block.tiles:
            self.grid[position.row][position.col] = block.block_id
    # Sätter alla värden i griden till 0, vilket gör att alla block "försvinner"
    def clear_grid(self):
        for row in range(self.num_rows):
            for col in range(self.num_cols):
                self.grid[row][col] = 0
    # Griden kollar ifall det finns rader där inget värde är 0, alltså ingen ruta på raden är tom = helt fylld
    def return_full_rows(self):
        self.full_lines = []
        for row in range(self.num_rows):
            full_line = True
            for col in range(self.num_cols):
                if self.grid[row][col] == 0:
                    full_line = False
                    break
            if full_line:
                self.full_lines.append(row)
        return self.full_lines

    # Hittar exakt vilka rader som är fulla
    def remove_full_rows(self):
        for full_row in self.return_full_rows():
            for row in range(full_row-1,0,- 1):
                self.move_row_down(row)
    # Flyttar ned raden och sätter radens värden till 0
    def move_row_down(self, from_row):
        to_row = from_row + 1
        for col in range(self.num_cols):
            self.grid[to_row][col] = self.grid[from_row][col]
            self.grid[from_row][col] = 0
    #ritar ut varje individuell rect med korresponderande färg och position
    def draw(self, surface):
        for row in range(self.num_rows):
            for col in range(self.num_cols):
                cell_value = self.grid[row][col]
                cell_rect = pygame.Rect(self.cell_size*col, self.cell_size*row,
                self.cell_size-1, self.cell_size-1)
                pygame.draw.rect(surface, self.colors[cell_value], cell_rect)

