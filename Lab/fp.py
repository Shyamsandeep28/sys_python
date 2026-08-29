class Dog:
    def speak(self):
        return "Woof"


class Cat:
    def speak(self):
        return "Meow"



# dog=Dog()
# print(dog.speak())

# cat=Cat()
# print(cat.speak())



class AnimalFactory:

    @staticmethod
    def create_animal(animal_type):

        if animal_type == "dog":
            return Dog()

        elif animal_type == "cat":
            return Cat()


# Client code
animal = AnimalFactory.create_animal("cat")

print(animal.speak())