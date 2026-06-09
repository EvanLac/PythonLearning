from tkinter import *
from tkinter import messagebox
from main import PhotoImage

photo = None

def click():
    old_window1.destroy()
    result = messagebox.askyesno(title="You better know this lol", message="First of all, did you know that I love you???")
    if result == True:
        window1 = Tk()
        text = Text(window1)
        text.insert(END, "You better know 🤨")
        text.pack()
        Button(window1, text="Close", command=window1.destroy).pack(side="bottom")
        window1.mainloop()
    elif result == False:
        window2 = Tk()
        no_answer = Text(window2)
        no_answer.insert(END, "Stop lying to yourself 🙄")
        no_answer.pack()
        Button(window2, text="close", command=window2.destroy).pack(side="bottom")
        window2.mainloop()



def create_window2():
    old_window2.destroy()
    result = messagebox.showinfo("Here's some pictures of Tigger :)")
    if result:
        window2 = Tk()
        # text = Text(window2,)
        # text.insert(END, "Here you go :)")
        # text.pack()
        photo = PhotoImage(file="Pictures of Tigger because you wont be able to see him often anymore ).png")
        label = Label(window2, image=photo)
        label.photo = photo
        label.config(image=photo)
        label.pack()
        Button(window2, text="Close", command=window2.destroy).pack(side="bottom")
        window2.mainloop()

old_window1 = Tk()
Button(old_window1,text="Click me!", command=click).pack(side='bottom')
old_window1.mainloop()

old_window2 = Tk()
Button(old_window2,text="Click me!", command=create_window2).pack(side='bottom')
old_window2.mainloop()
