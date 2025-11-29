from tkinter import *
from tkinter import messagebox
def fun():
    str1=int(e1.get())
    str2=int(e2.get())
    k=str1+str2
    result.set(k)
def fun1():
    str1=int(e1.get())
    str2=int(e2.get())
    k=str1-str2
    result.set(k)
def fun2():
    str1=int(e1.get())
    str2=int(e2.get())
    k=str1*str2
    result.set(k)
def fun3():
    str1=int(e1.get())
    str2=int(e2.get())
    k=str1/str2
    result.set(k)
top=Tk()
top.title("Hello Welcome")
top.geometry("400x300")
#b1=Button(top,text="Login")
#b1.pack(side=RIGHT)
 
name=Label(top,text="Enter the Number:")
name.grid(row=0,column=0,pady=2,padx=5)
e1=Entry(top,name="e1")
e1.grid(row=0,column=1)
Age=Label(top,text="Enter the Number:")
Age.grid(row=1,column=0,pady=10,padx=5)
e2=Entry(top,name="e2")
e2.grid(row=1,column=1)
b1=Button(top,text="+",command=fun,pady=5)
b1.grid(row=3,column=0)
b2=Button(top,text="-",command=fun1,pady=5)
b2.grid(row=4,column=0)
b3=Button(top,text="*",command=fun2,pady=5)
b3.grid(row=5,column=0)
b4=Button(top,text="/",command=fun3,pady=5)
b4.grid(row=6,column=0)
result = StringVar()
na=Label(top,textvariable=result)
na.grid(row=8,column=1)
top.mainloop()
