for i in range(1,56):
    if(number%i==0):
        sum_no+=i
if(sum_no==number):
    print(number,"is perfect")
else:
    print("not perfect")
