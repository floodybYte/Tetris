import pygame
import random

from grid import Grid
from colors import Colors



class Position:
    def __init__(self, row, col):
        self.row = row
        self.col = col

class Block:

    def __init__(self, grid):

        self.shapes = self.get_shapes()
        self.block_id = self.random_id()
        self.cells = dict()
        self.rotation_state = 0
        self.total_col_offset = 0
        self.total_row_offset = 0
        self.cell_size = 30
        self.num_rows = 20
        self.num_cols = 10

        self.tiles = {}
        self.current_shape = 0
        self.move_counter = 0
        self.end_game = False
        self.grid = grid
        self.landed = False


        self.colors = Colors.get_cell_colors()
    # Tar ett slumpmässigt block_id vilket korresponderar till vilket block som läggs ut
    def random_id(self):
        rand = random.randint(1, len(self.shapes))
        return rand
    # Kollar ifall det nästkommande rörelsen (rotation, höger, vänster, nedåt) är tillåtet
    def legal_move(self, row_offset, col_offset, rotation_state):
        tiles = self.shape_output(rotation_state)
        legal_col = True
        for position in tiles:
            #Om nästa position, antingen till nästa rad eller kolumn är tillåten, kör det! Annars stoppa rörelsen.
            col_position_attempt = col_offset + self.total_col_offset + position.col
            row_position_attempt = row_offset + self.total_row_offset + position.row
            if (col_position_attempt >= self.num_cols or col_position_attempt <= -1
                or row_position_attempt >= self.num_rows):
                legal_col = False
                break
            if self.grid.grid[row_position_attempt][col_position_attempt] != 0:
                legal_col = False
                break

        return legal_col

    def is_landed(self):
        return self.landed
    def is_game_over(self):
        return self.end_game

    # Flyttar blocket den angivna distansen om det är tillåtet
    def move_block(self, row_offset, col_offset):
        if self.legal_move(row_offset, col_offset, self.rotation_state) and not self.landed:
            self.total_col_offset += col_offset
            self.total_row_offset += row_offset
            self.move_counter += 1
        # Om det icke-tillåtna draget är någonstans nedåt måste blocket ha lagts ned!
        elif row_offset:
            self.landed = True
        # Om det icke-tillåtna förflyttningen är det absolut första som försöks, måste
        # alltså spelet ha tagit slut.
        elif self.move_counter == 0:
            self.end_game = True
    # Flyttar blocket till den lägsta tillåtna raden (detta sker om spelar tryckt space)
    def move_lowest_possible_position(self):
        row_offset = 1
        amount_of_skipped_rows = 0
        for i in range(self.num_rows):
            if self.legal_move(row_offset, 0, self.rotation_state):
                row_offset += 1
            else:
                self.move_block(i,0)
                amount_of_skipped_rows = i
                self.landed = True
                break

        return amount_of_skipped_rows

    # Hittar alla rutors positioner i blocket för att sedan rita ut det på griden
    def get_cell_positions(self):
        tiles = self.shape_output(self.rotation_state)

        new_position = []
        for position in tiles:
            position = Position(position.row + self.total_row_offset, position.col + self.total_col_offset)
            new_position.append(position)

        return new_position

    # Roterar blocket mellan dess 4 olika rotationsstadier, om den får det.
    def rotate_block(self):
        row_offset, col_offset = 0,0
        previous_rotation = self.rotation_state
        self.rotation_state += 1
        if self.rotation_state == 4:
            self.rotation_state = 0
        if not self.legal_move(row_offset, col_offset, self.rotation_state):
            self.rotation_state = previous_rotation

    # Ritar ut blocket på friden med hjälp av pygames rect-funktioner
    def draw(self, screen):
        self.tiles = self.get_cell_positions()
        for tile in self.tiles:
            tile_rect = pygame.Rect(tile.col*self.cell_size,tile.row*self.cell_size
                                    , self.cell_size-1, self.cell_size-1)
            pygame.draw.rect(screen, self.colors[self.block_id], tile_rect)

    # Returnerar positionerna av rutorna för blocket baserat på dess rotation
    def shape_output(self, rotation_state):

        cells = []

        for x in range(0, 4):
            for y in range(0, 4):
                match rotation_state:
                    # Avläser blockets position från self.shapes listan
                    case 0:
                        #Normal
                        if self.shapes[self.block_id-1][x + y * 4] == 1:
                            cells.append(Position(y, x))
                    case 1:
                        if self.shapes[self.block_id-1][x * 4 + 3 - y] == 1:
                            cells.append(Position(y, x))
                    case 2:
                        if self.shapes[self.block_id-1][3-x + (3-y)*4] == 1:
                            cells.append(Position(y, x))
                    case 3:
                        if self.shapes[self.block_id-1][(3-x)*4+y] == 1:
                            cells.append(Position(y,x))
        return cells

    # Här förvaras alla mina block som avläses med 1 för block-ruta och 0 för bakgrunds-ruta
    def get_shapes(self):
        shapes =        [[0, 0, 0, 0,
                          0, 1, 0, 0,
                          0, 1, 1, 0,         #block_id = 1
                          0, 0, 0, 0],
                         [0, 0, 0, 0,
                          0, 1, 1, 0,
                          0, 1, 1, 0,         #block_id = 2
                          0, 0, 0, 0],
                         [0, 0, 0, 0,
                          0, 1, 0, 0,
                          0, 1, 1, 0,         #block_id = 3
                          0, 0, 1, 0],
                         [0, 0, 1, 0,
                          0, 0, 1, 0,
                          0, 0, 1, 0,
                          0, 0, 1, 0],
                         [0, 0, 0, 0,
                          0, 1, 1, 1,
                          0, 1, 0, 0,
                          0, 0, 0, 0],
                         [0, 0, 0, 0,
                          0, 1, 1, 1,
                          0, 0, 0, 1,
                          0, 0, 0, 0],
                         [0, 0, 0, 0,
                          0, 1, 1, 1,
                          0, 0, 1, 0,
                          0, 0, 0, 0]
                         ]
        return shapes





