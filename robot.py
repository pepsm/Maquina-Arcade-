import random


class Robot:
    def __init__(self, name="Robot"):
        self.name = name
        self.game = ["pedra", "paper", "tisora"]

    def playing(self):
        return random.choice(self.game)