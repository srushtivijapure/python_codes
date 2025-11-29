sum=0
no=int(input("enter a number"))
while(no>0):
    rem=no%10
    sum=sum+rem
    no=no//10
print(sum)
