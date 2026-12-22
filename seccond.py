x=[10,20,20,40,10,50,]

f=float('-inf')
s=float('-inf')
for i in x:
    if i>f:
        s=f
        f=i
    else:
        if s<i and f>i:
            s=i
print(s)
