# # 1
# a = [1,2,3,4,5,6,7,8,9]
# a[ ::2] = 10,20,30,40,50 # the values are  more than the size.
# print(a)

# b = [1,2,3,4,5]
# print(b[3:0:-1]) #3 is a starting point and the ending point is before 0 , -1 indicate reverse order.

# # 2
# def func(value,values):
#     var = 1
#     values[0] = 44

# t = 3
# v = [1,2,3]
# func(t,v)
# print(t,v[0])

# # 3
# arr = [[1,2,3,4],
#        [4,5,6,7],
#        [8,9,10,11],
#        [12,13,14,15]]

# for i in range(0,4):
#     print(arr[i].pop())


# # 4
# def f(i,values = []):
#     values.append(i)
#     print(values)

# f(1)
# f(2)
# f(3)

# # 5
# ar = [1,2,3,4,5,6]
# for i in range(1,6):
#     ar[i-1] = ar[i]

# for i in range(0,6):
#     print(ar[i], end=" ")
# print()

# # 6
# d = {(1,2):1,(2,3):2,(4,5):3}
# print(d[4,5])

# # 7
# e = {'a':1,'b':2,'c':3}
# print(e['a','b']) # at a time multiple keys can not be use.


# # 8
# fruit = {}
# def addone(index):
#     if index in fruit:
#         fruit[index] += 1
#     else:
#         fruit[index] = 1

# addone("Apple")
# addone("Banana")
# addone("apple")
# print(len(fruit))

# # 9
# ary = {}
# ary[1] = 1
# ary['1'] = 2
# ary[1] += 1
# print(ary)
# sum = 0
# for k  in ary:
#     sum += ary[k]

# print(sum)

# #10
# my_dic = {}
# my_dic[1] = 1
# my_dic['1'] = 2
# my_dic[1.0] = 4
# print(my_dic)
# sum = 0
# for k  in my_dic:
#     sum += my_dic[k]

# print(sum)

# 11

dict = {'c':97,'a':96,'b':98}
for _ in sorted(dict):
    print(dict[_])

# id function is used to return the address.
var = 23
pi = 3.14
name = "Amit"
status = True
print(id(var))
print(id(pi))
print(id(name))
print(id(status))

