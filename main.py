import tkinter as tk

def conversion():
    input1 = float(e.get())
    answer = input1*2.54
    l2 = tk.Label(window, text = f"The centimeter conversion is: {answer} cm", bg = "green")
    l2.pack()

window = tk.Tk()
window.geometry("400x400")
window.title("Length Converter App")
l1 = tk.Label(window, text = "Enter the length in inches: ", bg = "red")
l1.pack()
e = tk.Entry(window)
e.pack()
b = tk.Button(window, text = "Click", bg = "red", command = conversion)
b.pack()

window.mainloop()