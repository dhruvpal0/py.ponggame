from tkinter import *

window = Tk()
window.title("Mile to Kilometer converter ")
window.minsize(width=500,height=500)
window.config(padx=100,pady=100)

def converter():
    mile =float(miles_input.get())
    km = 1.609 * mile
    kilomtr_result_label.config(text=f"{km}")

miles_input = Entry(width=10)
miles_input.grid(column=1,row=0)


miles_label = Label(text="Miles")
miles_label.grid(column=2,row=0)
miles_label.config(padx=10,pady=10)

equal_to_label = Label(text="is equal to ")
equal_to_label.grid(column=0,row=1)
equal_to_label.config(padx=10,pady=10)


kilomtr_result_label = Label(text=0)
kilomtr_result_label.grid(column=1,row=1)

kilo_mtr_label = Label(text="Km")
kilo_mtr_label.grid(column=2,row=1)
kilo_mtr_label.config(padx=10,pady=10)

calculate_button = Button(text="Calculate",command=converter)
calculate_button.grid(column=1,row=2)


window.mainloop()