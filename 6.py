import tkinter as tk
r=tk.Tk()
r.title("Number Product")
r.geometry("250x200")

def calc():
 v1=float(e1.get());v2=float(e2.get())
 r1.config(text=f"{v1} x {v2} = {v1*v2}")

tk.Label(r,text="Num1:").pack()
e1=tk.Entry(r);e1.pack()
tk.Label(r,text="Num2:").pack()
e2=tk.Entry(r);e2.pack()
tk.Button(r,text="Multiply!",command=calc,bg="lightblue").pack(pady=10)
r1=tk.Label(r,text="Result here",font=("Arial",14))
r1.pack()
r.mainloop()