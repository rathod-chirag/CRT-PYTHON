# # Inheritance.

# class College: # Base class 
#     def cn(self): # Member function of college.
#         print("Modern College")

# class Student(College): # Derived class
#     def st_info(self): # Member function
#         print("Name   : Dipak")
#         print("Branch : CSE")

# obj = Student() # Object created of child class.
# obj.cn() # accessing the College function using the Student object
# obj.st_info()  # accessing the Student function using the Student object
# print()

# # 2. Multilevel Inheritance
# class College: # Base class 
#     def cn(self): # Member function of college.
#         print("Modern College")

# class Student(College): # Derived class
#     def st_info(self): # Member function
#         print("Name   : Dipak")
#         print("Branch : CSE")

# class Exam(Student):
#     def subject(self):
#         print("Subject 1 : Design Enginnering")
#         print("Subject 2 : Math")
#         print("Subject 3 : C-Language")

# obj = Exam()
# obj.cn()
# obj.st_info()
# obj.subject()

# # 3. Multiple Inheritance.
# class Subject_M:
#     math = int(input("Math: "))
#     De = int(input("Design Enginnering: "))
#     c = int(input("C language: "))
#     eng = int(input("English: "))


# class Pract_M:
#     cpract = int(input("C language Practical: "))
    

# class Result(Subject_M,Pract_M): # class Resutl is inheriting from the class Subjec_M and the Pract_M
#     def total(self):
#         if self.math >= 40 and self.De >= 40 and self.c >= 40 and self.eng >= 40 and self.cpract >= 20:
#             print("pass")
#         else:
#             print("Fail")

# obj = Result()
# obj.total()

class A:
    def add(self,a,b):
        return a+b

class B:
    def sub(self,a,b):
        return a-b

class cal(A,B):
    def show(self):
        print("hello")

obj = cal()
print(obj.add(4,3))
print(obj.sub(4,3))

