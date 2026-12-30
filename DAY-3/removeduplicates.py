# Remove the duplicates from the array.
a = [3,2,3,1,2,4]
#Using the inbuild function.
# a = set(a)
# print(a)

# without using inbuilt function.
ar = []
for i in a:
    if i not in ar:
        ar.append(i)

print(ar)