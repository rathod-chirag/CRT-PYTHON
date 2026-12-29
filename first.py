# find the intersection.
a = [1,2,2,1]
b = [2,2]
l = len(a)
n = len(b)
c = []
for i in range(0,l):
    for j in range(0,n):
        if a[i]==b[j]:
            if a[i] in c:
                pass
            else:
                c.append(a[i])

# another best approach

for i in b:
    if i in a and i not in c:
        c.append(i)

print(c)


# for 3 

A = [1,2,3]
B = [2,3,4]
C = [3,4,5]

for i in A:
    if i in B and i in C:
        print(i)
