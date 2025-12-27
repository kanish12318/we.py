from tkinter import *
from PIL import Image,ImageTk
root=Tk()
root.geometry("300x180")
root.title("image")
upload=Image.open("img.jpg")
image=ImageTk.PhotoImage(upload)
label=Label(root,width=300,height=100,image=image)
label.place(x=50,y=0)
label2=Label(root,text="this is how to add an image in tkinter window")
label2.place(x=50,y=0)
root.mainloop()
