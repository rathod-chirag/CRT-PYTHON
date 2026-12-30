a = [5,3,9,2,9,8]
lar = a[0]
sec = a[0]

for i in a:
    if i > lar:
        lar = i
    elif i > sec and i < lar:
        sec = i

print(sec)