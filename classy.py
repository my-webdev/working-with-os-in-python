class Dog:

    def __init__(self,name,age):
       self.name=name;
       self.age=age;
    def printName(self):
        print(f"The product of 3*8 is: {3*8}")
        print(f"my dogs name is {self.name} and the age is {self.age}")
    def display(self):
        return "I print string of words"
my_dog=Dog("SIMBA",3)

my_dog.printName()
print(my_dog.display())
