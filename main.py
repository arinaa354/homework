class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.energy = 50
        self.happiness = 50

    def feed(self):
        self.hunger = max(0, self.hunger - 30)
        self.energy = min(100, self.energy + 15)
        print(f"{self.name} поїв і задоволений!")

    def play(self):
        self.happiness = min(100, self.happiness + 20)
        self.energy = max(0, self.energy - 20)
        self.hunger = min(100, self.hunger + 30)
        print(f"{self.name} пограв і тепер щасливий")

    def sleep(self):
        self.energy = min(100, self.energy + 30)
        self.hunger = min(100, self.hunger + 15)
        print(f"{self.name} добре поспав!")

    def status(self):
        print(f" {self.name}) — "
              f"Голод: {self.hunger}, Енергія: {self.energy}, Щастя: {self.happiness}")
pet = Pet("Мурко")

pet.status()
pet.feed()
pet.play()
pet.sleep()
pet.status()