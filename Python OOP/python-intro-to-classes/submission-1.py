
class Pet:
    def __init__(self, name: str, species: str):
        self.name = name
        self.species = species



# Do not modify below this line
my_pet = Pet("Fluffy", "cat")
my_rhino= Pet("horn", "rhino")
print(f"My pet is a {my_pet.species} named {my_pet.name}")
