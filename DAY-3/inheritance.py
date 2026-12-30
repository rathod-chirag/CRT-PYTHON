# Inheritance.

class College: # Base class 
    def cn(self): # Member function of college.
        print("Modern College")

class Student(College): # Derived class
    def st_info(self): # Member function
        print("Name   : Aman")
        print("Branch : IT")

obj = Student() # Object created of child class.
obj.cn() # accessing the College function using the Student object
obj.st_info()  # accessing the Student function using the Student object