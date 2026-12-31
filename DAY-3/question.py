
# n =  int(input())
# a = list(map(int,input().split()))
# res = []
# for i in range(0,n-1):
#     s = a[i]-a[i+1]
#     res.append(s)

# sum = 0
# for i in res:
#     sum += abs(i)
# print(sum)

# import datetime
# date = datetime.datetime.now()
# print("It's now:{:%d/%m/%y %H:%M:&S}".format(date))


# # Power of 2's
# s = [2**i for i in range(1,11)]
# print(s)

# # List of number square.
# s = [i**2 for i in range(1,11)]
# print(s)

# s = [i*i for i in range(1,11)]
# print(s)

# vl = [i for i in s if i % 2 == 0]
# print(vl)

# # to create a dictionary.
# square = {x:2*x for x in range(1,6)}
# print(square)

# double = {x:2*x for x in range(1,6)}
# print(double)

# # to take a multiple input at a same time // in single line.
# a,b = [int(x) for x in input("Enter 2 number : ").split()]
# print(f"a={a},b={b}")

# a,b,c = [float(x) for x in input("Enter 3 number : ").split()]
# print(f"a={a},b={b},c={c}")

# # replace the all the occurance of the string with another string.
# s = "abababababbbabbab"
# s1 = s.replace("a","b")
# print(s)
# print(s1)

s = ""
s1 = s.replace("difficult","easy")
print(s1)