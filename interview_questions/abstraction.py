'''
In abstract class not create object first we can import Abc module
and later we can import abstractmethod in abstract class atleast we 
have one abstract method is there we can mentioned on method @abstract 
method.
'''
from abc import ABC , abstractmethod
class Animal(ABC):
    @abstractmethod
    def move(self):
        pass

class Human(Animal):
    def move(self):
        print('Iam walking')

class Snake(Animal):
    def move(self):
        print("hi")

def main():
    # a1 = Animal()  
    h1 = Human()
    h1.move()
    s1 = Snake()
    s1.move()

   
if __name__ == '__main__':
    main() 

