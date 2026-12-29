# WAP to return multiple values at a time 
def arithmetic(val1,val2): # called function.
    add = val1 + val2
    sub = val1 - val2
    mul = val1 * val2
    div = val1 / val2

    return add,sub,mul,div



val1 = int(input("Enter Value 1:"))
val2 = int(input("Enter Value 2:"))

# print(arithmetic(val1,val2)) # calling function
result = arithmetic(val1,val2)
print(result)


# how many types of  arguments are pass to function.
# 1. keyword argument
# 2. positional argument
# 3. default argument
# 4. variable length argument / variable number of argument

#Positional Argument
def  information(firstname,lastname): 
    print(firstname)
    print(lastname)

information("Anuj","surve") # position argument, position are define.

#keyword  argument
def  info(FirstName,LastName): 
    print(FirstName)
    print(LastName)

FirstName = "Golu"
LastName = "Navan"

info(FirstName,LastName) #keyword argument

# default argument
def cityName(city = "Nashik"): # default argument. already  sets the value  in the function if no parameter are pass.
    print(city)

cityName("Mumbai")
cityName("Nagpur")
cityName()

# Variable length / number of arguments
def cityNames(*name):
    print(name) # return the tuple

cityNames('Pune','Nashik','YTL','AMT','Nagpur')

# WAP to check the day  is weekend or working day.
def week(day):
    if day == "saturday" or day=="sunday":
        print("weekend")
    else:
        print("working day")

day = input("Enter the day : ")
day = day.lower()
week(day)

#WAP for change calculation with respect to total amount.
def calculate_notes(amount):
    print("100 notes = ", amount // 100)
    print("50 notes = ", (amount % 100)//50)
    print("20 notes = ", ((amount % 100)%50)//20)
    print("10 notes = ", (((amount % 100)%50)%20)//10)
    print("5 notes = ", ((((amount % 100)%50)%20)%10)//5)
    print("2 notes = ", (((((amount % 100)%50)%20)%10)%5)//2)
    print("1 notes = ", ((((((amount % 100)%50)%20)%10)%5)%2)//1)

amount = int(input("enter the amount : "))
calculate_notes(amount)


