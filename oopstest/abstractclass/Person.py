#Create an abstract class Person with constructor to initialize name.Add an abstract method display_role().
#Implement it in Teacher
from abc import ABC,abstractmethod
class Person(ABC):
    def __init__(self,name):
        self.name=name

    @abstractmethod
    def display_role():
        pass

class Teacher(Person):
    def __init__(self, name):
        self.name=name

    def display_role(self):
        print(f"My self {self.name}. I am a teacher.")

teacher1 = Teacher("Rajasai")
teacher1.display_role()

teacher2 = Teacher("Sandhya")
teacher2.display_role()