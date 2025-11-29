s="welcome to python"
s1=s.split(" ")
print(s1)
l1=[]
for i in range(len(s1)):
    if(i%2==0):
        l1.append(s1[i])
    else:
        l1.append(s1[i][::-1])
print(l1)


