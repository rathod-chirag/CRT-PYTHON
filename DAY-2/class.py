# 1. Introduction to class in python
class New: # initialization of the class 
    x = 10  # static variable
    def display(self): # method
        print("Hello world!")

obj = New() # initializatio of the class object.
obj.display() # calling a method using the object.
print(obj.x) # 

# 2. Constructors in python.

class Newclass:
    def __init__(self): # constructor (user define)
        print("constructor always run first.")

    def show(self):  # method
        print("welcome to class level programming.")

ob = Newclass()
ob.show()
ob1 = Newclass()

# 3. Parametwerize constructor
class HOD:
    def __init__(self, name, mobile_no, email):
        self.name = name
        self.mobile_no = mobile_no
        self.email = email

    def show(self):
        print('name = ', self.name)
        print('mobile no = ', self.mobile_no)
        print('email = ',self.email)

obj = HOD('Ajay',29098978,'ajay@gmail.com')
obj.show()

# 4. Instance Variable.
# it will create a seperate variables for every  objects.
# changing one object variable does not affect other objects variable.
class new:
    def __init__(self):
        self.a = 10 # instance variable.

obj1 = new()
obj2 = new()
obj3 = new()
obj2.a = 20
print(obj1.a)
print(obj2.a)
print(obj3.a)


# 5. Static variable
# same variable for all the other objects does not create a seperate variables.
# using the class, variable value can be change.
class new:
    a = 10 # static variable.
    def __init__(self):
        self.name = 'Sujal'

ob1 = new()
ob2 = new()
ob3 = new()
new.a = 50
print(new.a)
print(obj2.a)
print(obj3.a)

# 6. Difference between Static and Instance Variable.
class College:
    cn = "Modern College"  # Static Variable
    def __init__(self):
        self.sn = "Aman"  # Instance Variable.

pr = College()
te = College()
ac = College()

print("Principal=",pr.cn,"  ",pr.sn)
print("Teacher=",te.cn,"  ",te.sn)
print("Accountant=",ac.cn,"  ",ac.sn)
print()
College.cn = "HBD"
pr.sn = "Ashish"
print("Principal=",pr.cn,"  ",pr.sn)
print("Teacher=",te.cn,"  ",te.sn)
print("Accountant=",ac.cn,"  ",ac.sn)



# 7. Static Method

class Student:
    @staticmethod  # decorator
    def get_info(firstname,lastname):
        print("personal info - ",firstname," ",lastname )

    
    @staticmethod
    def contact_info(mobile_no,roll_no):
        print("contact details - ", mobile_no," ",roll_no)

Student.get_info("Nishant","Jadhao")
Student.contact_info(234567890,123)

# Declaring the instance variable outside a class by using object

class Stu:
    def __init__(self):
        self.name = "Kumar"
        self.roll_no = 102 # declaring a instance variable

    def get_data(self):
        self.s_mb = 1234567890 # declaring a instance variable

objs = Stu()
objs.get_data()
del objs.s_mb
objs.s_branch = "IT" # adding instace variable by using object
print(objs.__dict__) # provide all  the data  of the object / return all the variable values in key and value pair.

