from tkinter import *
import random
def roll_dice():
    values=['\u2680','\u2681','\u2682','\u2683','\u2684','\u2685']
    res=random.choice(values)
    l1.config(text=res)
    l1.pack()
tk=Tk()
l1=Label(tk,font=('',300))
b1=Button(text="roll",command=roll_dice)
b1.pack()
tk.mainloop()
