rows = 6
k = 2 * rows - 2
for i in range(rows, -1, -1):
    for j in range(k, 0, -1):
        print(end=" ")
    k = k + 1
    for j in range(0, i + 1):
        if(i%2==0):
            if(j%2==0):                
                print("1", end=" ")
            else:
                print("0", end=" ")
    print("")
