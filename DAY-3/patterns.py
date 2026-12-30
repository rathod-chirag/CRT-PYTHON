# 1. Number square pattern.
n =  int(input("Enter the number of rows:"))
for i in range(0,n):
    for j in range(0,n):
        print(i+1,end=" ")
    print()

print()

# 2. Print the square of alphabates.
n =  int(input("Enter the number of rows:"))
for i in range(0,n):
    for j in range(0,n):
        print(chr(64+i+1),end=" ") # 96=a, 65=A
    print()

print()

# 3. Print the number square in reverse. 
n =  int(input("Enter the number of rows:"))
for i in range(0,n):
    for j in range(0,n):
        print(n-i,end=" ")
    print()

print()

# 4. square star pattern.
n =  int(input("Enter the number of rows:"))
for i in range(0,n):
    for j in range(0,n):
        print("*",end=" ")
    print()

print()

# 5. Alphabate right angle trangle.
n =  int(input("Enter the number of rows:"))
for i in range(0,n):
    for j in range(0,i+1):
        print(chr(64+i+1),end=" ") # 96=a, 65=A
    print()

print()

# 6. Reverse Alphabate right angle trangle
n =  int(input("Enter the number of rows:"))
for i in range(1,n+1):
    for j in range(1,n+2-i):
        print(chr(65+n-i),end=" ") # 96=a, 65=A
    print()
print()

# 7. Number pyramid.
n =  int(input("Enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        print(i,end=" ") # 96=a, 65=A
    print()
print()