

class Colors:

    #Alla färger som används i spelet
    black = (0, 0, 0)
    yellow = "#E7E136"
    light_blue = "#36E7E1"
    dark_blue = "#363CE7"
    purple = "#8936E7"
    green = "#94E736"
    orange = "#EB8933"
    brown = "#D2691E"


    @classmethod

    #Returnerar färgerna som jag sätter ut på griden som en classmethod
    def get_cell_colors(cls):
        return [cls.black, cls.yellow, cls.light_blue, cls.dark_blue, cls.purple,
                cls.green, cls.orange, cls.brown]
