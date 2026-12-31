a  = [4,3,2,7,8,1,2,5,5]
d = []

for i in a :
    if a.count(i)>1:
        if i not in d:
            d.append(i)

print(d)