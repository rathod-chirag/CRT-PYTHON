# # Simple calculator.
# import sys
# def add():
#     v1 = int(input("Enter first value: "))
#     v2 = int(input("Enter second value: "))
#     print("Add=",v1+v2)

# def sub():
#     v1 = int(input("Enter first value: "))
#     v2 = int(input("Enter second value: "))
#     print("Sub=",v1-v2)

# def mul():
#     v1 = int(input("Enter first value: "))
#     v2 = int(input("Enter second value: "))
#     print("Mul=",v1*v2)

# def div():
#     v1 = int(input("Enter first value: "))
#     v2 = int(input("Enter second value: "))
#     print("Div=",v1/v2)

# while(True):
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiplication")
#     print("4. Division")
#     print("5. Exit")

#     choice = int(input("Enter Your choice: "))

#     if choice == 1:
#         add()
#     elif choice == 2:
#         sub()
#     elif choice == 3:
#         mul()
#     elif choice == 4:
#         div()
#     elif choice == 5:
#         sys.exit()
#     else:
#         print("Enter the valid choice from the option!")

# Dictionary 0.


d = {"C": 3,"B":2,"A":1}
s_d = dict(sorted(d.items())) # sorted by keys.
print(s_d)
r_d = dict(reversed(s_d.items())) # reverse
print(r_d)
# d = d.clear()
# print(d)
sorted_by_val = dict(sorted(d.items(), key=lambda item: item[1])) # sorted by values
print(sorted_by_val)
