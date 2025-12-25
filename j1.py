from tkinter import *
from tkinter import messagebox 
from PIL import Image, ImageTk

# Setting up Main Window
root = Tk()
root.title('Denomination  Counter')
root.configure(bg='Light blue')
root.geometry('650x400')

# Adding Image and Labels in the Main Window
upload = Image.open("img.jpg")
#Resize the image using resize() method
upload = upload.resize((300, 300))
image = ImageTk.photoImage(upload)
label = Label(root, image=image, bg='Light blue')
label.place(x=180, y=20)

label1 = Label(root,
               text="Hey User ! Welcome to Denomination Counter Application.",
               bg='Light blue')
label1.place(relx=0.5, y=340, anchor=CENTER)

# Function to display a messagebox and proceed if ok is clicked
def msg():
    msgBox = messagebox.showinfo(
        "Alert", "Do you want to calculate the denomination count?")
    if msgBox == 'ok':
        topwin()

# Adding Buttons to the main window
button1 = Button(root,
                 text="Let's get started!",
                 command=msg,
                 bg='brown',
                fg='white')
button1.place(x=260, y=360)

# Function for opening new/top window
def topwin():
    top = Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg='Light grey')
    top.geometry("600X350+50+50")


    label1 = Label(top, text="Enter total amount", bg='Light grey')
    entry = Entry(top)
    lbl = Label(top, text="Here are number ofnotes for each denomination", bg='Light grey')

    l1 = Label(top, text="2000", bg='Light grey')
    l2 = Label(top, text="500", bg='Light grey')
    l3 = Label(top, text="100", bg='Light grey')

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    
    def calculator():
         try:
             global amount
             amount = int(entry.get())
             note2000 = amount // 2000
             amount = 2000
             note500 = amount // 500
             amount = 500
             note100 = amount // 100

             t1.delete(0,END)
             t2.delete(0,END)
             t3.delete(0,END)

             t1.delete(END, str(note2000))
             t2.delete(END, str(note500))
             t3.delete(END, str(note100))
         except ValueError:
             messagebox.showerror("Error", "Please enter a valid number.")

    btn = Button(top, text='Calculate', command=calculator, bg='brown', fg='white')

    # Centering Widgets in the top Window
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

    root.mainloop()