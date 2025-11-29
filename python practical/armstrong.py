no=153
temp=no
sum_no=0
while (temp>0):
    rem=temp%10
    sum_no+=rem**3
    temp=temp//10
if(sum_no==no):
    print(no,"is armstrong")
else:
    print("the number isn't armstrong")
