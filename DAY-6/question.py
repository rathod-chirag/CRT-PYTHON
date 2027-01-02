'''
A company is transmitting data to another server. The data is in the form of numbers. To secure 
the data during transmission, they plan to obtain a security key that will be sent along with the 
data. The security key is identified as the count of the repeating digits in the data.
Write an algorithm to find the security key for the data.

Input : 
The input consists of an integer data, representing the data to be transmitted.

Output :
Print an integer representing the security key for the given data. If no data is repeated it should 
display
-1
'''
k = input()
rep = []
for i in k:
    if k.count(i)>1:
        if i not in rep:
            rep.append(i)

count = len(rep)
if count:
    print(count)
else:
    print(-1)