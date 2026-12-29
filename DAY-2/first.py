# Strings problems.
name = "Dyaneshwar"
print(name[:]) #print the string.
print(name[1:]) #print the string from the index 1 to end.
print(name[:-1]) #print the string till the -1 index.
print(name[0:6:2])  #print the string expect every second charecter till the limit.
print(name[:5]) #print the string till the index 5.
print(name[-2:]) #print the string from -2 to the end.

# 1
name = "harshvardhan"
newname = set(name)
uniq = set()
for i in name:
    print(i, end=" ")
print()
# find the duplicate elements.
for i in name:
    if name.count(i) > 1:
        uniq.add(i)

print(uniq)
print(newname)

s = "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())
