import random


class Thermometer:
    def __init__(self):
        self.celsius = round(random.uniform(34, 42), 1)

    def display_status(self):
        if self.celsius > 37.0:
            print(f"Temperature: {self.celsius} (fever)")
        else:
            print(f"Temperature: {self.celsius}")


termometr = Thermometer()
termometr.display_status()
