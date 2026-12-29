name = "harshvardhan"
rev = ""
print(name[::-1])
i = len(name)-1
while(i >= 0):
    print(name[i],end=" ")
    rev += name[i]
    i -= 1

print()
print(rev)