from tkinter import *

root = Tk(className="Gambling machine") # used to create new widgets
frame = Frame(root)
frame.pack()
button1 = Button(frame, text="Roll again")
button1.pack()

C = Canvas(root, height=200, width=400)
#image = C.create_image()
oval = C.create_oval(100,120,320,50,fill="green")
C.pack()

root.mainloop()