# Count the Positive and the Negative number count.
a = [-1,-2,3,1,4,-3,-4,0,9,8]
neg = 0
pos = 0
for i in a:
    if i < 0:
        neg += 1
    else:
        pos += 1

print(f"Positive={pos}, Negative={neg}")