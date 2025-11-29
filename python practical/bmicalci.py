from tkinter import *
def bmi():
    wt=int(e1.get())
    ht=int(e2.get())
    result=wt/ht**2
    l1.config(text=result)
tk=Tk()
tk.title("BMI CALCULATOR")
e1=Entry(tk)
e2=Entry(tk)
l1=Label(tk)
b1=Button(text="calculate",command=bmi)
e1.pack()
e2.pack()
l1.pack()
b1.pack()
tk.mainloop()
