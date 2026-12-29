name = input("Enter the string : ")
name =  name.lower()
con = 0
vow = 0
vowels =['a','e','i','o','u']
for i in name:
    if i in vowels:
        vow += 1
    else:
        con += 1

print("Consonent", " ", con)
print("Vowels", " ", vow)


v =['a','e','i','o','u']

w = input("Enter the string : ")
found = []
for i in w:
    if i in v:
        if i not in found:
            found.append(i)

print("Found vowels=",found)
print("Found vowels=",len(found),"form the given word=",w)


