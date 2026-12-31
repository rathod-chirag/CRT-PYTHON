'''
Abstraction :- 

  An abstract class can be considered as a blueprint for other classes.
It allows you to create a set of methods that must be created within
any child classes built from the abstract class.
A class which contains one or more abstract methods is called an abstract class. 
An abstract method is a method that has a declaration but does not have an 
implementation. 

While we are designing large functional units we use an abstract class. 
When we want to provide a common interface for different implementations of a component, 
we use an abstract class.  '''

'''
Why use Abstract Base Classes :
By defining an abstract base class, 
you can define a common Application Program Interface(API) for a set of subclasses.
This capability is especially useful in situations where a third-party is going to provide implementations, 
such as with plugins, but can also help you when working in a large 
team or with a large code-base where keeping all classes in your mind
is difficult or not possible.'''

'''
    How Abstract Base classes work :
    By default, Python does not provide abstract classes. 
    Python comes with a module which provides the base for defining Abstract Base classes(ABC) 
    and that module name is abc. 
    ABC works by decorating methods of the base class as abstract and then registering 
    concrete classes as implementations of the abstract base. 
    A method becomes abstract when decorated with the keyword @abstractmethod. 
    For Example –'''

# from abc import ABC, abstractmethod
# class Help4code(ABC):
#     @abstractmethod # Decorator 
#     def training(self):
#         pass

#     @abstractmethod
#     def placement(self):
#         pass

#     @abstractmethod
#     def level(self):
#         pass

# class Aashish(Help4code):
#     def training(self):
#         print('C','C++','Java')

#     def placement(self):
#         print("Java Placement")

#     def level(self):
#         print("Basic")
# class Ankush(Help4code):
#     def training(self):
#         print('Python','Django')

#     def placement(self):
#         print("Python Placement.")
#     def level(self):
#             print("Basic")
    
# class Prashant(Help4code):
#     def training(self):
#         print('Machin Learning')

#     def placement(self):
#         print("Data science Placement")

#     def level(self):
#             print("Intermediate")

# class Chirag(Help4code):
#     def training(self):
#         print('Cyber Security')

#     def placement(self):
#         print("Cyber Security Placement")

#     def level(self):
#             print("Intermediate")

# obj1 = Aashish()
# obj1.training()
# obj1.placement()
# obj1.level()

# obj2 = Ankush()
# obj2.training()
# obj2.placement()
# obj2.level()


# obj3 = Prashant()
# obj3.training()
# obj3.placement()
# obj3.level()

# obj4 = Chirag()
# obj4.training()
# obj4.placement()
# obj4.level()
