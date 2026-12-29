# Remove duplicates from the string.
name = "harshvardhan"
newname = ""
for i in name:
    if i not in newname:
        newname += i

print(newname)

uniq = set()
# find the unique elements.
for i in name:
    if name.count(i) < 2:
        uniq.add(i)

print(uniq)