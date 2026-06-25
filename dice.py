import random

class Dice:
    """Represents a generic die.

    Attributes:
        sides (int): The number of sides on the die.

    """
    def __init__(self, sides):
        self.sides = sides

    def roll_die(self):
        """Prints a number between 1 and the number of sides on the die. 
            Requires import random
        """
        print(f"The die has rolled a {random.randint(1, self.sides)}")
        return

die_6 = Dice(6)
die_10 = Dice(10)
die_20 = Dice(20)

for die in [die_6, die_10, die_20]:
    for i in range(10):
        die.roll_die()

