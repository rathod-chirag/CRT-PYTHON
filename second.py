# 1.move zero to the end
A = [0,1,0,3,12]
for i in A:
    A.remove(i)
    A.append(i)

print(A)

# 2.Rotate  Array by k position.

a = [1,2,3,4,5,6,7,8,9]
a[ ::2] = 10,20,30,40,50,60
print(a)

# 3.
