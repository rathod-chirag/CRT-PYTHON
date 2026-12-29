str = input("Enter the string:")
st = str.capitalize()
f = False
left = 0
right = len(st)-1
while(right > left):
    if st[left] == st[right]:
        f = True
    else:
        f = False
    right -= 1
    left += 1

if f :
    print("Palindrome.")
else:
    print("Not Palindrome.")