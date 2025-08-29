

class Animal:
    def move(self):
        # Base class has a generic move
        print("This animal moves in some way.")

class Dog(Animal):
    def move(self):
        print("Dog runs 🐕")

class Bird(Animal):
    def move(self):
        print("Bird flies 🐦")

class Fish(Animal):
    def move(self):
        print("Fish swims 🐟")


# --- Testing polymorphism ---
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()  # Same method, different behavior
