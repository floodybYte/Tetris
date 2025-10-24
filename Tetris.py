import sys
import pygame
from grid import Grid
from block import *
import math
from text import *


#pygame startar
pygame.init()
#Skärmstorlek
x = 400
y= 700
screen = pygame.display.set_mode((x, y))
clock = pygame.time.Clock()
pygame.display.set_caption('Tetris')


#Klossen börjar på rotationen 0 (0,1,2,3 finns det)
rotation_state = 0
tick = 0
points = 0
#Hur snabbt klossen rör ned sig i sekunder
starting_speed = 1
speed = starting_speed
#printar griden
game_Grid = Grid()
#game_Grid.print_grid()

#Skapar ett block-objekt och placerar den ungefär i mitten
block = Block(game_Grid)
block.move_block(0, 2)

#Text
points_text = PointText(x/2, y - 50, "Poäng: 0", 20)
speed_text = SpeedText(x-50, y-600, "Speed: " + str(1/starting_speed), 22)

placed_blocks_counter = 0

run = False
if __name__ == "__main__":
    run = True



def restart_game(points_at_end):

    """Här kommer "Game Over" skärmen upp och väntar på att användaren trycker 'r' """

    r_pressed = False
    game_over_text = Text(x-200, y-500, "Game Over. Points: " + str(points_at_end), 34, (80,20,20))
    while not r_pressed:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    r_pressed = True
                    break
        screen.blit(game_over_text.text, game_over_text.text_rect)
        pygame.display.flip()
        clock.tick(60)

while run:
    """Min main funktion där hela spellogiken sker
    Full förklaring nedan"""
    space_pressed = False
    fallen_rows = 0
    #för alla händelser som har skett sedan while loopen har väntat
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            #om något av dessa är att användaren har tryckt X på fönstret, stäng ned det.
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                block.move_block(0,-1)
            elif event.key == pygame.K_RIGHT:
                block.move_block(0,1)
            elif event.key == pygame.K_DOWN:
                block.move_block(1,0)
            elif event.key == pygame.K_UP:
                block.rotate_block()
            elif event.key == pygame.K_r:
                game_Grid.clear_grid()
            elif event.key == pygame.K_SPACE:
                fallen_rows = block.move_lowest_possible_position()
                space_pressed = True

    screen.fill((40,40,40))
    #Ritar skärmen
    game_Grid.draw(screen)
    # Ritar ut vår kloss på skärmen
    block.draw(screen)


    # Kör ifall blocket har landat antingen på marken eller på ett annat block
    if block.is_landed():

        # Var femte placerat block ska variabeln 'speed' sänkas med 5%, vilket ökar hastigheten
        if placed_blocks_counter % 5 == 0 and placed_blocks_counter:
            speed -= 0.05*speed

            # Uppdaterar spelets poäng-system så att man får mer poäng desto längre man överlever
            points_text.update_point_scaling(speed)
            speed_text.update_speed_text(speed)
        placed_blocks_counter += 1
        if space_pressed:
            # Ifall användaren har tryckt space ska man få fler poäng baserat på antalet rader man "skippat"
            points_text.give_quick_points(fallen_rows)
        else:
            # Användaren har placerat klossen helt normalt och får normala poäng
            points_text.give_placing_points()

        # Lägger till blocket i griden och tar bort rader
        game_Grid.place_block_in_grid(block)
        amount_of_full_rows = len(game_Grid.return_full_rows())
        game_Grid.remove_full_rows()

        # Ifall spelaren har lyckats avklara en hel rad, ska spelet ge poäng och flytta ned
        # raderna över.
        if amount_of_full_rows:
            #Ger rätt poäng
            points_text.give_row_points(amount_of_full_rows)
            amount_of_full_rows = 0

        # Ett nytt block skapas på game_Grid
        block = Block(game_Grid)

        # Blocket centreras
        block.move_block(0, 2)

        # Körs ifall det inte längre går att placera ut ett block
        if block.is_game_over():

            points_at_end = points_text.return_points()

            # Ritar ut blocket så att spelaren får se exakt hur situationen såg ut när man förlorade
            pygame.display.flip()

            # Kör funktionen restart_game och går bara vidare om användaren trycker 'r'
            restart_game(points_at_end)

            # Tar bort allt från griden och börjar om från 0 poäng
            points_text.reset_points()
            speed_text.reset_speed(starting_speed)
            game_Grid.clear_grid()

            # Spelhastigheten är likadan som den var från början
            speed = starting_speed
            placed_blocks_counter = 0

            # Blocket som har skapats tidigare placeras i mitten
            block.move_block(0, 2)

    #Hur snabbt klossen åker ned av sig själv (ca 'speed' rutor i sekunden)
    tick += 1
    if int(tick/(math.ceil(speed*60))) >= 1:
        block.move_block(1,0)
        tick = 0


    #Uppdaterar skärmen så att vi nu kan se allt vi har ritat ut.
    screen.blit(points_text.text, points_text.text_rect)
    screen.blit(speed_text.text, speed_text.text_rect)
    pygame.display.flip()



    #kör 60 gånger i sekunden
    clock.tick(60)


# Algoritm:
# I kronologisk ordning sker följande:
#   1 - Ett block och ett grid-objekt skapas med färger från klassen Colors
#   2 - Main loopen kollar ifall användaren har tryckt på en tangent, i sådana fall flytta på blocket
#   3 - Bakgrunden, griden, och blocket ritas ut på fönstret
#   4 - Loopen kollar att ifall blocket har landat ska den ge poäng och skapa ett nytt, och
#       om inget block får placeras ut är spelet slut och en text ska skrivas ut där den man kan
#       starta om spelet och den slutgiltiga poängen skrivs ut
#   5 - Loopen kollar att ifall det är dags att automatiskt flytta ned blocket en rad, i sådana fall, flytta ned
#   6 - Loopen ritar ut texten (så att den hamnar överst)
#   7 - PyGame uppdaterar så att allt syns på datorskärmen