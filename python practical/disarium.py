L=3
number=135
temp=number
sum_no=0
while(number>0):
    rem=number%10
    sum_no+=rem**L
    number=number//10
    L-=1
if(sum_no==temp):
    print(temp,"is disarium")
else:
    print(temp,"isn't disarium")
