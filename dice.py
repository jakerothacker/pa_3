import random

class Dice:
    """A generic die
    """
    def __init__(self, sides):
        self.sides = sides

    def roll_die(self):
        print(f"The die has rolled a {random.randint(1, self.sides)}")
        return

die_6 = Dice(6)
print(isinstance(die_6, Dice))  
die_6.roll_die()
