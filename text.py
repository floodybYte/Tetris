import pygame
import math



# Här sköts all texthantering


class Text:
    def __init__(self, x, y, string, size, background_color):
        self.x = x
        self.y = y

        self.font = pygame.font.SysFont("Arial", size)
        self.text = self.font.render(string, True, (255, 255, 255), background_color)
        self.text_rect = self.text.get_rect()
        self.text_rect.center = (x, y)


class PointText(Text):
    def __init__(self, x, y, string, size):
        Text.__init__(self, x, y, string, size, (40,40,40))
        self.points = 0
        self.point_scaling = 1

    # Ger poäng för ett normalt-placerat block
    def give_placing_points(self):
        self.points += 5*self.point_scaling
        self.update_point_text()
    # Ger poäng för att ha tryckt space och skippat rader
    def give_quick_points(self, fallen_rows):
        self.points += int(fallen_rows*1.5*self.point_scaling)
        self.update_point_text()
    # Ger poäng för att avklara hela rader
    def give_row_points(self, completed_rows):
        self.points += 100*completed_rows*self.point_scaling
        self.update_point_text()
    # Här sätts poängen till noll och sätter self.point_scaling till det normala
    def reset_points(self):
        self.points = 0
        self.update_point_text()
        self.point_scaling = 1

    # Funktionen som uppdaterar texten varje gång self.points uppdateras
    def update_point_text(self):
        self.text = self.font.render('Points: ' + str(self.points), True, (255, 255, 255), (40,40,40))
        self.text_rect = self.text.get_rect()
        self.text_rect.center = (self.x, self.y)
    # Uppdaterar hur mycket mer poäng man ska få allt eftersom spelet blir svårare
    def update_point_scaling(self, speed):
        self.point_scaling = math.ceil((self.point_scaling / speed)**0.5)
    # Returnerar exakt hur många poäng spelaren fick vid slutet av spelet
    def return_points(self):
        return self.points

class SpeedText (Text):
    def __init__(self, x, y, speed, size):
        Text.__init__(self, x, y, speed, size, "#00008b")

    def update_speed_text(self, speed):
        self.text = self.font.render("Speed: " + str(round(1/speed,2)), True, (255, 255, 255), (40, 40, 40))
        self.text_rect = self.text.get_rect()
        self.text_rect.center = (self.x, self.y)
    def reset_speed(self, starting_speed):
        self.update_speed_text(starting_speed)



