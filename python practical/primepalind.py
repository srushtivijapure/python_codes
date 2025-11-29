def palindrome(num):
    return (str(num)==str(num)[::-1])
def prime(num):
    if(num<2):
        return False
    for i in range(2,int(num**0.5)+1):
        if(num%i==0):
            return True
    return False
for i in range(1,99):
    if(palindrome(i)and prime(i)):
        print(i,"is both prime and palindrome")
    else:
        print(i,"is not both prime and palindrome")
