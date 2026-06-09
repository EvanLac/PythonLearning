from tkinter import *

#widgets = GUI elements: buttons, textboxes, labels, images
#windows = serves as a container to hold or contain widgets

# window = Tk() #instantiate an instance of a window
# window.geometry("420x420")
# window.title("My first GUI program")
#
# icon = PhotoImage(file="derpy pikachu.png")
# window.iconphoto(True, icon)
# window.config(background="#5d00fc")
#
# window.mainloop() #place window on computer screen and listen for events
#****************************************************************************
# labels

# window = Tk()
#
# photo = PhotoImage(file='derp.png')
#
#
#
# label = Label(window,
#               text="Hi how are you :)",
#               font=("Arial",40, "bold"),
#               fg="#00ff00",
#               bg="black",
#               relief=RAISED,
#               bd=10,
#               padx=20,
#               pady=20,
#               image=photo,
#               compound="bottom")
# label.pack()
# label.place(x=100,y=200)
#
#
#
# window.mainloop()
#****************************************************************************
#Buttons
#
# count = 0
#
#
# def click():
#     global count
#     count += 1
#     print(count)
#
#
#
#
# window = Tk()
#
#
# photo = PhotoImage(file="cookie.png")
#
# button = Button(window,
#                 text="This is a button!",
#                 command=click,
#                 font=("Comic Sans", 30,),
#                 fg="purple",
#                 bg="black",
#                 activeforeground="purple",
#                 activebackground="black",
#                 state=ACTIVE,
#                 image=photo,
#                 compound="bottom")
# button.pack()
#
#
# window = Tk()
#****************************************************************************
#Entry Box : text box that accepts a single line of user input
#
# def submit():
#     username = entry.get()
#     print("hello " + username)
#     # entry.config(state=DISABLED)
#
# def delete():
#     entry.delete(0,END)
#
# def backspace():
#     entry.delete(len(entry.get())-1, END)
#
# window = Tk()
#
# entry = Entry(window,
#               font=("arial",50),
#               fg="purple",
#               bg="black",
#               show="*")
#
# # entry.insert(0,'Spongebob')
# entry.pack(side=LEFT)
#
# submit_button = Button(window, text="submit",command=submit)
# submit_button.pack(side=RIGHT)
#
# delete_button = Button(window, text="delete",command=delete)
# delete_button.pack(side=RIGHT)
#
# backspace_button = Button(window, text="backspace",command=backspace)
# backspace_button.pack(side=RIGHT)
#
# window.mainloop()
#****************************************************************************
#check box
#
# def display():
#     if(x.get() == 1):
#         print("You agree!")
#     else:
#         print("You don't agree :(")
#
# window = Tk()
#
# picture = PhotoImage(file="cookie.png")
#
#
# x = IntVar()
#
# check_button = Checkbutton(window,
#                            text="I agree to something",
#                            variable = x,
#                            onvalue=1,
#                            offvalue=0,
#                            command=display,
#                            font=("arial", 20),
#                            fg="purple",
#                            bg="black",
#                            activeforeground="purple",
#                            activebackground="black",
#                            padx = 25,
#                            pady=10,
#                            image=picture,
#                            compound="right")
#
# check_button.pack()
# window.mainloop()
#****************************************************************************
#radio buttons = similar to checkboc, but you can only choose one from a group

#
# food = ["pizza", "hamburger", "poutine"]
#
# def order():
#     if(x.get() == 0):
#         print("You chose the pizza")
#     elif(x.get()== 1):
#         print("You chose the hamburger")
#     elif(x.get()== 2):
#         print("You chose the poutine")
#     else:
#         print("Huh?")
#
#
# window = Tk()
#
# pizza = PhotoImage(file="pizza.png")
# burger = PhotoImage(file="burger.png")
# poutine = PhotoImage(file="poutine.png")
# foodImages = [pizza,burger,poutine]
#
# x = IntVar()
#
# for i in range(len(food)):
#     radio_button = Radiobutton(window,
#                                text=food[i], #adds text to radio buttons
#                                variable=x, # groups radio buttons together if they share the same variable
#                                value=i, #assigns each radio button a different value
#                                padx=25, #adds patting on x axis
#                                pady=10, #adds patting on y axis
#                                font=("Impact", 50),
#                                image=foodImages[i], #adds image to radio buttons
#                                compound='left',
#                                fg="purple",
#                                bg="black",
#                                activeforeground="purple",
#                                activebackground="black",
#                                command=order) # set command of radio button to function
#                                # indicatoron= 0, #eliminates circle buttons
#                                # width=375)
#
#
#     radio_button.pack(anchor=W)
#
#
#
#
# window.mainloop()
#****************************************************************************
#
# def submit():
#     print("The temperature is: " + str(scale.get()) + " degrees C")
#
#
#
# window = Tk()
#
# flame = PhotoImage(file="fire.png")
# hotLabel = Label(image=flame)
# hotLabel.pack()
#
#
#
# scale = Scale(window,
#               from_=100,
#               to= 0,
#               length=600,
#               orient=VERTICAL, #orientation of scale
#               font = ("consolas, 20"),
#               tickinterval = 10, #adds numeric indicators for value
#               # showvalue = 0
#               resolution= 5, # inceremnt of slider
#               troughcolor="#69EAFF",
#               fg= "red",
#               bg="black")
#
# # scale.set(scale['from']-scale["to"]/ 2+scale["to"])
# scale.pack()
#
# snow = PhotoImage(file="snowflake.png")
# coldLabel = Label(image=snow)
# coldLabel.pack()
#
# button = Button(window,text="submit",command=submit)
# button.pack()
#
#
#
# window.mainloop()
#****************************************************************************
#list box

# def submit():
#     food = []
#
#     for index in listbox.curselection():
#         food.insert(index,listbox.get(index))
#
#     print("You have ordered: ")
#
#     for index in food:
#         print(index)
#
#
# def add():
#     listbox.insert(listbox.size(),entryBox.get())
#     listbox.config(height=listbox.size())
#
# def delete():
#     for index in reversed(listbox.curselection()):
#         listbox.delete(index)
#     listbox.config(height=listbox.size())
#
#
# window = Tk()
#
# listbox = Listbox(window,
#                   bg="#f7ffde",
#                   font=("constantia",35),
#                   width=12,
#                   selectmode= MULTIPLE)
# listbox.pack()
#
# listbox.insert(1,"pizza")
# listbox.insert(2,"pasta")
# listbox.insert(3,"garlic bread")
# listbox.insert(4,"soup")
# listbox.insert(5,"salad")
#
#
#
# entryBox = Entry(window)
# entryBox.pack()
#
# submitButton = Button(window, text="submit", command=submit)
# submitButton.pack()
#
#
# addButton = Button(window, text="add", command=add)
# addButton.pack()
#
#
# deleteButton = Button(window, text="delete", command=delete)
# deleteButton.pack()
#
#
# window.mainloop()
#****************************************************************************
# message box
from tkinter import messagebox

# def click():
#     # messagebox.showinfo(title="This is an info message box", message= "You are a person")
#     # while (True):
#     #     messagebox.showwarning(title="WARNING!", message="You have a virus!")
#     # messagebox.showerror(title="ERROR!", message="Something went wrong")
#
#     if messagebox.askokcancel(title="ask ok cancel", message="Do you want to do the thing?"):
#         print("You did a thing!")
#     else:
#         print("You cancel a thing :(")
#     if messagebox.askretrycancel(title="ask ok cancel", message="Do you want retry the thing?"):
#         print("You retried a thing!")
#     else:
#      print("You cancel a thing :(")
#
#    # if messagebox.askyesno(title="ask yes or no", message="Do you like cake"):
#    #     print("I like cake too! :)")
#    # else:
#    #     print("Why do you not like cake? :(")
#
#    # answer = messagebox.askquestion(title="ask question", message="Do you like pie?")
#    # if (answer == "yes"):
#    #          print("I like pie too! :)")
#    # else:
#    #      print("Why do you not like pie? :(")
#    #
#    #  answer = messagebox.askyesnocancel(title="yes no cancel", message="do you like to code?", icon="info")
#    #  if(answer == True):
#    #      print("you like to code!")
#    #  elif(answer == False):
#    #      print("Then why are you watching a video on coding?")
#    #  else:
#    #      print("You have dodged the question")
#
#
# window = Tk()
#
# button = Button(window, command=click, text="click me!")
# button.pack()
#
#
# window.mainloop()
#****************************************************************************
#color picker
#
# from tkinter import colorchooser #submodule
#
#
# def click():
#     color = colorchooser.askcolor()
#     window.config(bg = color[1]) # change background color
#
#
# window = Tk()
#
# window.geometry("420x420")
# button = Button(window, text="click me", command=click)
# button.pack()
#
#
#
#
#
# window.mainloop()
#****************************************************************************
#text widget = functions like a text are, you can enter multiple lines of text
#
# def submit():
#     input = text.get("1.0", END)
#     print(input)
#
#
# window = Tk()
# text = Text(window,
#            bg="light yellow",
#             font=("Ink Free",25),
#             height=8,
#             width=20,
#             padx=20,
#             pady=20,
#             fg="purple"
#             )
# text.pack()
# button = Button(window,text="submit",command=submit)
# button.pack()
#
# window.mainloop()
#****************************************************************************
# from tkinter import filedialog
#
# def openFile():
#     filepath = filedialog.askopenfilename(initialdir="C:\\Users\\wazss\\PycharmProjects\\PythonPractice",
#                                           title="Open file okay?",
#                                           filetypes= (("text files","*.txt"),
#                                                       ("all files","*.*")))
#     file = open(filepath, "r")
#     print(file.read())
#     file.close()
#
# window = Tk()
#
# button = Button(text="Open", command=openFile)
# button.pack()
#
#
# window.mainloop()
#****************************************************************************
# from tkinter import filedialog
#
# def saveFile():
#     file = filedialog.asksaveasfile(initialdir="C:\\Users\\wazss\\PycharmProjects\\PythonPractice",
#                                     defaultextension=".txt",
#                                     filetypes=[
#                                         ("Text file", ".txt"),
#                                         ("HTML file", ".html"),
#                                         ("All files", ".*"),
#                                     ])
#
#     if file is None:
#         return
#     # filetext = str(text.get("1.0", END))
#     filetext = input("Enter some text I guess: ")
#     file.write(filetext)
#     file.close()
#
# window = Tk()
#
# button = Button(text="save", command=saveFile)
# button.pack()
# text = Text(window)
# text.pack()
#
#
# window.mainloop()
#****************************************************************************
#Menu bar

# def openFile():
#     print("File has been opened")
#
# def saveFile():
#     print("File has been saved")
#
# def cut():
#     print("You cut some text!")
#
# def copy():
#     print("You copied some text!")
#
# def paste():
#     print("You pasted some text!")
#
# window = Tk()
#
# menubar = Menu(window)
# window.config(menu=menubar)
#
# fileMenu = Menu(menubar, tearoff=0)
# menubar.add_cascade(label="File",menu=fileMenu)
# fileMenu.add_command(label="Open",command=openFile)
# fileMenu.add_command(label="Save",command=saveFile)
# fileMenu.add_separator()
# fileMenu.add_command(label="Exit",command=quit)
#
#
# editMenu = Menu(menubar, tearoff=0)
# menubar.add_cascade(label="Edit",menu=editMenu)
# editMenu.add_command(label="Cut",command=cut)
# editMenu.add_command(label="Copy",command=copy)
# editMenu.add_command(label="Paste",command=paste)
#
#
#
# window.mainloop()
#****************************************************************************
#Frames

# window = Tk()
#
# frame = Frame(window,bg="pink",bd=5, relief=SUNKEN)
# frame.place(x=0,y=0)
#
# Button(frame,text="W",font=("Consolas",25),width = 3).pack(side=TOP)
# Button(frame,text="A",font=("Consolas",25),width = 3).pack(side=LEFT)
# Button(frame,text="S",font=("Consolas",25),width = 3).pack(side=LEFT)
# Button(frame,text="D",font=("Consolas",25),width = 3).pack(side=LEFT)
# window.mainloop()
#****************************************************************************
# multiple windows

# def create_window():
#     new_window = Tk() # Toplevel() = new window 'on top' of the other windows, linked to a 'bottom' window
#                       # Tk() = new independent window
#     old_window.destroy() #close out of the old window
#
#
# old_window= Tk()
#
# Button(old_window,text="Create new window",command=create_window).pack()
#
# old_window.mainloop()
#****************************************************************************
# window tabs
from tkinter import ttk

# window = Tk()

# notebook = ttk.Notebook(window) #widget that manages a collection of windows/displays

# tab1 = Frame(notebook) #new frame for tab1
# tab2 = Frame(notebook) #new frame for tab2

# notebook.add(tab1,text="Tab 1")
# notebook.add(tab2,text="Tab 2")
#notebook.pack(expand=True,fill="both") #expand = expand to fill any space not otherwise used
                                        # fill = fill the space on x and y axis

#Label(tab1,text="Hello, this is tab#1",width=50,height=25).pack() #adds text to tab1
#Label(tab2,text="Goodbye this is tab#2",width=50,height=25).pack() #adds text to tab2

#window.mainloop()
#****************************************************************************
#grid() = geometry manager that organizes widgets in a table-like structure in a parent class

# window = Tk()
#
# titleLabel = Label(window,text="Enter your info",font=("Arial",25)).grid(row=0,column=0,columnspan=2)
#
# firstNameLabel = Label(window,text="First name: ",width=20,bg="red").grid(row=1,column=0)
# firstNameEntry = Entry(window).grid(row=1,column=1)
#
# lastNameLabel = Label(window,text="Last name: ",bg="green").grid(row=2,column=0)
# lastNameEntry = Entry(window).grid(row=2,column=1)
#
# emailLabel = Label(window,text="Email: ",bg="blue",width=30).grid(row=3,column=0)
# emailEntry = Entry(window).grid(row=3,column=1)
#
# submitButton = Button(window,text="Submit").grid(row=4,column=0,columnspan=2)
#
# window.mainloop()
#****************************************************************************
#progress bar
# from tkinter.ttk import *
# import time
#
# def start():
#     GB = 50
#     download = 0
#     speed = 2
#     while(download<GB):
#         time.sleep(0.05)
#         bar["value"]+=(speed/GB)*100
#         download+=speed
#         percent.set(str(int((download/GB)*100))+"%")
#         text.set(str(download)+"/"+str(GB)+" GB completed")
#         window.update_idletasks()
#
#
# window =Tk()
#
# percent = StringVar()
# text = StringVar()
#
# bar = Progressbar(window,orient=VERTICAL,length=300)
# bar.pack(pady=10)
#
# precentLabel = Label(window,textvariable=percent).pack()
# taskLabel = Label(window,textvariable=text).pack()
#
#
#
# button = Button(window,text="download",command=start).pack()
#
#
# window.mainloop()
#****************************************************************************
#canvas = widget that is used to draw graphs, plots, images in a window

# window = Tk()
#
# canvas = Canvas(window,height=500, width=500)
# # canvas.create_line(0,0,500,500,fill="blue",width=5)
# # canvas.create_line(0,500,500,0,fill="red",width=5)
# # canvas.create_rectangle(50,50,250,250,fill="purple")
# # points=[250,0,500,500,0,500]
# # canvas.create_polygon(points,fill="purple",outline="black",width=5)
# # canvas.create_arc(0,0,500,500,style=PIESLICE,start=270,extent=180)
# canvas.create_arc(0,0,500,500,fill="red",extent=180,width=10)
# canvas.create_arc(0,0,500,500,fill="white",extent=180,start=180,width=10)
# canvas.create_oval(190,190,310,310,fill="white",width=10)
#
#
# canvas.pack()
#
# window.mainloop()
#****************************************************************************
#key events
# def doSomething(event):
#     #print("You pressed: " + event.keysym)
#     label.config(text=event.keysym)
#
#
# window = Tk()
#
# window.bind("<Key>",doSomething)
#
# label =Label(window,font=("Helvetica",100))
# label.pack()
#
#
# window.mainloop()
#****************************************************************************
#mouse events

# def doSomething(event):
#     print("Mouse cooridinates" + str(event.x)+ "," + str(event.y))
#
#
# window = Tk()
#
# # window.bind("<Button-1>",doSomething) #left mouse button
# # window.bind("<Button-2>",doSomething) #middle mouse button
# # window.bind("<Button-3>",doSomething) #right mouse button
# # window.bind("<ButtonRelease>",doSomething)
# # window.bind("<Enter>",doSomething) # enter the window
# # window.bind("<Leave>",doSomething) # leave the window
# window.bind("<Motion>",doSomething) # where the mouse moved
#
# window.mainloop()
#****************************************************************************
#Drag and Drop

# def drag_start(event):
#     widget = event.widget
#     widget.startX = event.x
#     widget.startY = event.y
#
# def drag_motion(event):
#     widget = event.widget
#     x = widget.winfo_x() - widget.startX + event.x
#     y = widget.winfo_y() - widget.startY + event.y
#     widget.place(x=x,y=y)
#
# window = Tk()
#
# label = Label(window,bg="purple",width=10,height=5)
# label.place(x=0,y=0)
#
# label2 = Label(window,bg="yellow",width=10,height=5)
# label2.place(x=100,y=100)
#
#
# label.bind("<Button-1>",drag_start)
# label.bind("<B1-Motion>",drag_motion)
#
# label2.bind("<Button-1>",drag_start)
# label2.bind("<B1-Motion>",drag_motion)
#
# window.mainloop()
#****************************************************************************
#Moving images with keys

#with window
# def move_up(event):
#     label.place(x=label.winfo_x(),y=label.winfo_y()- 10)
#
# def move_down(event):
#     label.place(x=label.winfo_x(),y=label.winfo_y()+ 10)
#
# def move_left(event):
#     label.place(x=label.winfo_x()-10, y=label.winfo_y())
#
# def move_right(event):
#     label.place(x=label.winfo_x()+10,y=label.winfo_y())
#
#
# window = Tk()
# window.geometry("500x500")
#
# window.bind("<w>", move_up)
# window.bind("<s>", move_down)
# window.bind("<a>", move_left)
# window.bind("<d>", move_right)
#
# window.bind("<Up>", move_up)
# window.bind("<Down>", move_down)
# window.bind("<Left>", move_left)
# window.bind("<Right>", move_right)
#
# photo = PhotoImage(file="racecar.png")
# label = Label(window,image=photo)
# label.place(x=0,y=0)
#
#
#
#
# window.mainloop()

#with canvas
#
# def move_up(event):
#     canvas.move(image,0,-10)
#
# def move_down(event):
#     canvas.move(image,0,10)
#
# def move_left(event):
#     canvas.move(image,-10,0)
#
# def move_right(event):
#     canvas.move(image,+10,0)
#
# window = Tk()
#
# window.bind("<w>", move_up)
# window.bind("<s>", move_down)
# window.bind("<a>", move_left)
# window.bind("<d>", move_right)
# window.bind("<Up>", move_up)
# window.bind("<Down>", move_down)
# window.bind("<Left>", move_left)
# window.bind("<Right>", move_right)
#
# canvas = Canvas(window,width=500,height=500)
# canvas.pack()
#
# photo = PhotoImage(file="racecar.png")
# image = canvas.create_image(0,0,image=photo,anchor = NW)
# window.mainloop()
#****************************************************************************
#Animations
# import time
#
# #constants
# WIDTH = 500
# HEIGHT = 500

#variables
# xVelocity = 3
# yVolocity = 2
#
#
# window = Tk()
#
# canvas = Canvas(window,width=WIDTH,height=HEIGHT)
# canvas.pack()
#
# photo = PhotoImage(file="ufo.png")
# my_image = canvas.create_image(0,0,image=photo,anchor=NW)
#
# # background_photo = PhotoImage(file="space.png")
# # background = canvas.create_image(0,0,image=background_photo,anchor=NW)
#
# image_width = photo.width()
# image_height = photo.height()
#
# while True:
#     coordinates = canvas.coords(my_image)
#     print(coordinates)
#     if(coordinates[0]>=(WIDTH-image_width) or coordinates[0]<0):
#         xVelocity = -xVelocity
#
#     if (coordinates[1] >= (HEIGHT - image_height) or coordinates[1] < 0):
#         yVolocity = -yVolocity
#     canvas.move(my_image,xVelocity,yVolocity)
#     window.update()
#     time.sleep(0.01)
#
# window.mainloop()
#****************************************************************************
#Animate multiple objects
# import time
# from ball import *
#
#
# window = Tk()
#
# # #constants
# WIDTH = 500
# HEIGHT = 500
#
#
#
# canvas = Canvas(window,width=WIDTH,height=HEIGHT)
# canvas.pack()
#
# volley_ball = Ball(canvas,0,0,100,1,1,"white")
# tennis_ball = Ball(canvas,0,0,50,4,3,"yellow")
# basket_ball = Ball(canvas,0,0,90,8,7,"orange")
#
# while True:
#     volley_ball.move()
#     tennis_ball.move()
#     basket_ball.move()
#     window.update()
#     time.sleep(0.01)
#
# window.mainloop()
#****************************************************************************
#Clock Program
# from time import *
#
# def update():
#     time_string = strftime("%I:%M:%S %p")
#     time_label.config(text=time_string)
#
#     day_string = strftime("%A")
#     day_label.config(text=day_string)
#
#     date_string = strftime("%B,%d,%Y")
#     date_label.config(text=date_string)
#
#     window.after(1000,update)
#
# window = Tk()
#
# time_label = Label(window,font=("Arial",50),fg="purple",bg="black")
# time_label.pack()
#
# day_label = Label(window,font=("Ink Free",25),fg="yellow",bg="black")
# day_label.pack()
#
# date_label = Label(window,font=("Ink Free",30),fg="yellow",bg="black")
# date_label.pack()
#
# update()
#
# window.mainloop()
#****************************************************************************




