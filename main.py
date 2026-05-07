class Bird:
    def fly(self):
        pass

class Eagle(Bird):
    def fly(self):
        return "Eagle is flying"

class Sparrow(Bird):
    def fly(self):
        return "Sparrow is flying"

class Duck(Bird):
    def fly(self):
        return "Duck is flying"

def make_bird_fly(bird: Bird):
    return bird.fly()

eagle = Eagle()
sparrow = Sparrow()
duck = Duck()

print(make_bird_fly(eagle))  # Eagle is flying
print(make_bird_fly(sparrow))  # Sparrow is flying
print(make_bird_fly(duck))  # Duck is flying
```

```python
class Bird:
    def fly(self):
        pass

class Eagle(Bird):
    def fly(self):
        return "Eagle is flying"

class Sparrow(Bird):
    def fly(self):
        return "Sparrow is flying"

class Duck(Bird):
    def fly(self):
        return "Duck is flying"

class Fish:
    def swim(self):
        return "Fish is swimming"

def make_animal_move(animal):
    if isinstance(animal, Bird):
        return animal.fly()
    elif isinstance(animal, Fish):
        return animal.swim()
    else:
        raise ValueError("Invalid animal type")

eagle = Eagle()
sparrow = Sparrow()
duck = Duck()
fish = Fish()

print(make_animal_move(eagle))  # Eagle is flying
print(make_animal_move(sparrow))  # Sparrow is flying
print(make_animal_move(duck))  # Duck is flying
print(make_animal_move(fish))  # Fish is swimming
