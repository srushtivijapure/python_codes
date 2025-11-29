for x in range(1,10):
    print(x)
for i in range(0,4):
    print("\n")
    for j in range(0,i+1):
        print("*",end="")
print("\n")
print("\n","pattern below")
n=5 #rows
for i in range(1,n+1):
    if(i<=(n+1)//2):
        num_stars=2*i-1
    else:
        num_stars=2*(n-i)+1
    print(" *"*num_stars)

print("\n")
rows=4
for i in range(rows,0,-1):
    for j in range(rows-1):
        print("",end="")
    for j in range(2*i-1):
        print("1",end="0")
    print()
