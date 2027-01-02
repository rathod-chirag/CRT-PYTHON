'''
    Q. choose two cards whose product is maximum the other and return there sum.
    Input :-  1. line --> number of cards
              2. line --> cards numbers
    Output:-  Sum of the pair having the maximum product.
     
'''
n = int(input())
a = list(map(int,input().split()))
max_prod = 0
summ = 0
for i in range(0,n):
    for j in range(0,n):
        if a[i]*a[j] > max_prod and i != j:
            max_prod = a[i] * a[j]
            summ = a[i] + a[j]

print(summ)