# Find the minimum and the maximum from the array.
a = [5,3,9,2,8]
# a = list(map(int, input().split())) # take a user input
mx = a[0]
mn = a[0]
for i in a:
    if i > mx:
        mx = i
    elif i < mn:
        mn = i

print("Min-",mn," ","Max-",mx)