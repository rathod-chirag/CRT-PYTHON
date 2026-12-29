# maximum consicative ones.
a = [1,1,0,1,1,1,0,1,1,1,1]
cnt = 0
mx = cnt
for i in a:
    for j in range(1,len(a)):
        if i == a[j]:
            cnt = cnt+1
            
        else:
            mx = cnt
            cnt = 0

if mx > cnt:
    print(mx)
else:
    print(cnt)

inp = [1,2,3,4]
res = []
for i in inp:
    a = 1 
    for j in inp:
        if i != j:
            a = a * j

    res.append(a)

print(res)