# Polymorphism:
# 1. Method Overloading.
''' Python does not supprt the method overloading. 
    It consider only the last method. Not all the method.
    But it can be imoplemented by default  arguments.
'''
# " f = day + ((13*m-1)//5) + d + (d//4) + (c // 4) - (2 * c) --> f%7 ==> day"
# class Arithmetic:
#     def add(self,a):
#         print(a)

#     def add(self,a,b):
#         print(a+b)

#     def add(self,a,b,c):
#         print(a+b+c)

# obj = Arithmetic()
# # obj.add(10)
# # obj.add(10,20)
# obj.add(1,2,3)

# 2. Constructor Overloading.
''' 
   Constructor overloading is not possible in python.
   if we create multiple constructor then the last constructor will be consider.
'''

# class Arith:
#     def __init__(self):
#         print("There is no arguments")

#     def __init__(self,a):
#             print("Passing 1 arguments")

#     def __init__(self,a,b):
#             print("Passing 2 arguments")
# # obj = Arith()
# # obj = Arith(10)
# obj = Arith(10,20)


# # 3. Operator Overloading.
# class Deposite:
#     def __init__(self,cash):
#         self.cash = cash
# d1 = Deposite(1500)
# d2 = Deposite(2000)
# print(d1+d2)


# Magic Method.
''' 
   Magic method available for every operator to overload any operator.
   We have to overrinde that method in class . the  __add__ method is magic method.
   Which gets called when we add two objects.
'''
# class Deposite:
#     def __init__(self,cash):
#         self.cash = cash
#     def __add__(self, other): # Magic Method.
#         return self.cash + other.cash
    
# d1 = Deposite(1500)
# d2 = Deposite(2000)
# print(d1+d2)

# # Use of format in python.
# print('Subject Marks : ')
# math = 70
# phy = 50
# che = 60
# print("Physics ={}, Chemistry ={}, Math ={}".format(phy,che,math))
# print("Physics ={0}, Chemistry ={1}, Math ={2}".format(phy,che,math))
# print("Physics ={x}, Chemistry ={y}, Math ={z}".format(x=phy,y=che,z=math))

# total = phy+che+math
# print("Total Marks",f"{total}")
# print("Roll no=","7".zfill(4))

"""
   Method Overriding :
   Method overriding co relating with inheritance because here 
   parent and child relationship comes under the consideration.
   In case of inheritance parent class property by default available for 
   child class also that means child can also use parent property.

   So suppose child is not happy with parent class property then child 
   can redefine its own property as per the requirement, This is called 
   as method overriding.

   Overriding supports both method and constructor overriding.
"""

# # Example:

# class Rbi: # Base class.
#    def homeloan_ROI(self): # Method created in parent class.
#         print("Home Loan rate of interest = 7.5%")

#    def carLoan(self):
#        print("Car loan rate of interest = 8%")


# class sbi(Rbi): # Derived class.
#     def homeloan_ROI(self): # overriding the method in child class.
#       print("Home Loan rate of interest = 6.5%")
        
# obj = sbi()
# obj.homeloan_ROI()
# obj.carLoan()


# # Accesing the parent class method in chlid class using super method.

# class Rbi: # Base class.
#    def homeloan_ROI(self): # Method created in parent class.
#         print("Home Loan rate of interest = 7.5%")

#    def carLoan(self):
#        print("Car loan rate of interest = 8%")


# class sbi(Rbi): # Derived class.
#     def homeloan_ROI(self): # overriding the method in child class.
#       print("Home Loan rate of interest = 6.5%")
#       super().homeloan_ROI() # using the super method we can called the parent method which has been override.
        
# obj = sbi()
# obj.homeloan_ROI()
# obj.carLoan()

# Constructor overriding.

class Father:
     def __init__(self): # Father class constructor.
        print("Father:- i am allready at breakfast table.")

class Child(Father):
     def __init__(self): # Child class constructor.
        super().__init__() # super method to use the parent class method inside the child class method.
        print("Child:- i will be late for breakfast.")

obj = Child()
