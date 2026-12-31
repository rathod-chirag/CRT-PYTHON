# Wipro Coding question.
"""
    The manager of a supermarket wants to organize an event in which he will distribute gift 
    hampers to the winners of the event. The manager has planned in such a way that each 
    customer has to pick the product in a pair and each pair has different types of products. Any two
    customers can't pick the same type of product pair but the price may be same. There are N types 
    of products and each product has a price. He will offer the gift hampers to those customers for
    whom the difference of the price of the products pickedby them is equal to the given integer value K

    Write an algorithm to help the Manager find the total numbers of lucky customers who will get the gift hampers.

    INPUT:

    ProductTypes: an integer representing the types of products(N) 
    numk, an integer representing the given value K 
    prices, a list of integers representing the price of the products.

"""

# n = int(input())
# price = int(input())
# a = list(map(int,input().split()))
# count = 0
# for i in a:
#     dif = i - price
#     if abs(dif) in a:
#         count += 1
# print(count)

# # Q.2 print the following pattern.
# """
# 1 5
# 2 4
# 4 2
# 5 1
# """
# for i in range(1,6):
#     if i == 3:
#         continue
#     else:
#         print(i," ",6-i)

# # using the zip function.
# # inside the zip  function we can store multiple range.

# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i == 3:
#         continue
#     print(i," ",j)

# Q. WAP to access each cjharecter of the string in forward and backword direction by using while loop

# s = "Learning Python is very easy !!!"
# n = len(s)
# i = 0
# print("Forword Direction")
# while i<n:
#     print(s[i],end=" ")
#     i += 1

# print()
# print("Backword Direction")
# i = -1
# while i>=-n:
#     print(s[i],end=" ")
#     i=i-1

# Q WAP Write a program to accept student name and marks from the keyboard and create a dictionary.
#   also display student marks by taking student name as input.
# n = int(input("Enter the number of sudent: "))
# d = {}
# for i in range(n):
#     name = input("Enter Student name: ")
#     marks = input("Enter Student marks: ")
#     d[name]=marks
# while True:
#     name = input("Enter Student name to get marks: ")
#     marks = d.get(name,-1) #)(key,default) if key present then the value of key is return else the default will return
#     if marks == -1:
#         print("Student Not Found")
#     else:
#         print("The marks of ",name,"are",marks)

#     option = input("Do you want to find another student marks[YES/NO]")
#     if option == "NO":
#         break
# print("Thanks for using our application.")

# Q Displaying the charecter with there even or odd position.

# s = input("Enter the string: ")
# i = 0
# print("Charecter's at even position: ")
# while i < len(s):
#     print(s[i],end=",")
#     i = i + 2

# print()
# i = 1
# print("Charecter's at odd position: ")
# while i < len(s):
#     print(s[i],end=",")
#     i = i + 2


# Q finding the largest from the each row.

# a = [[100,198,333,323],
#      [122,232,221,111],
#      [223,565,245,764]]
# n = len(a)
# for i in range(n):
#     print(max(a[i]))



