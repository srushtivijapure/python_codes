with open("gc calender lab.txt","r")as f1:
    data=f1.read()
with open("file2.txt","w")as f2:
    f2.write(data)
print("done")

