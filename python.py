n=int(input('enter the n value'))
r=0
while n>0:
    t=n%10
    r=r*10+t
    n=n//10
if r%11==0:
    print('divisible by 11')
else:
    print('not d by 11')
    
