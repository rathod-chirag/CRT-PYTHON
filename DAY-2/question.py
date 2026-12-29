# counting the special symbolls and the white space in the message.
st = input("enter the message : ")
count = 0
for i in st:
    if not i.isalnum():
        count += 1

print(count)