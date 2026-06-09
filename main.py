from tkinter import *
from tkinter import messagebox

tigger_photo = None
pictures = None

def click():
    old_window1.destroy()
    result = messagebox.askyesno(title="You better know this lol", message="First of all, did you know that I love you???")
    if result == True:
        window1 = Tk()
        text = Text(window1,font=("Arial", 25),
                    fg="#d14545",
                    bg="black",
                                )
        text.insert(END, "You better know 🤨")
        text.pack()
        Button(window1, text="Close", command=window1.destroy).pack(side="bottom")
        window1.mainloop()
    elif result == False:
        window2 = Tk()
        no_answer = Text(window2,
                         font=("Arial", 25),
                         fg="yellow",
                         bg="purple")
        no_answer.insert(END, "Stop lying to yourself 🙄")
        no_answer.pack()
        Button(window2, text="close", command=window2.destroy).pack(side="bottom")
        window2.mainloop()



def create_window2():
    old_window2.destroy()
    result = messagebox.showinfo(message="Here's some pictures of Tigger :)")
    if result:
        window2 = Tk()
        tigger_photo = PhotoImage(file="Pictures of Tigger because you wont be able to see him often anymore ).png")
        label = Label(window2, image=tigger_photo)
        label.photo = tigger_photo
        label.config(image=tigger_photo)
        label.pack()
        Button(window2, text="Close", command=window2.destroy).pack(side="bottom")
        window2.mainloop()

def create_window3():
    old_window3.destroy()
    result = messagebox.showinfo(message="Happy 1 year anniversary!!!")

    if result:
        window3 =Tk()
        text = Text(window3, font=("Arial", 20),
                    fg="#a400eb",
                    bg="black")
        text.pack()
        hardcoded_text = "Happy anniversary princess! I love you so so much and I am so grateful we made it this far :).\n I can't wait to see what the future has in hold for the both of us,\n" \
                        "You mean so much to me and you have helped me grow as a person and I really appreciate that ❤. You are such an amazing human being and I love everything about you: your looks, personality, the way you act silly around me, just everything 😍\n" \
                         "You are my beautiful princess and I hope this lasts until we are old together. I love youuuuuuuuuuuuuuuu ❤😘😍 (close this for a nice pictures :)) "

        text.insert(END,hardcoded_text)
        Button(window3, text="Close", command=window3.destroy).pack(side="bottom")
        window3.mainloop()

def create_window4():
    old_window4.destroy()
    result = messagebox.showinfo(message="Pictures of you and us")
    if result:
        window4 = Tk()
        window4.geometry("1920x1018")
        pictures = PhotoImage(file="Pictures_of_us.png")
        label = Label(window4, image=pictures)
        label.photo = pictures
        label.config(image=pictures)
        label.pack()
        Button(window4, text="Close", command=window4.destroy).pack(side="bottom")
        window4.mainloop()



old_window1 = Tk()
Button(old_window1,text="Click me!", command=click).pack(side='bottom')
old_window1.mainloop()

old_window2 = Tk()
Button(old_window2,text="Click me!", command=create_window2).pack(side='bottom')
old_window2.mainloop()

old_window3 = Tk()
Button(old_window3,text="Click me!", command=create_window3).pack(side='bottom')
old_window3.mainloop()

old_window4 = Tk()
Button(old_window4,text="Click me!", command=create_window4).pack(side='bottom')
old_window4.mainloop()