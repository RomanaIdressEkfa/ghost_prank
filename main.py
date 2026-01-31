
import tkinter
from PIL import Image, ImageTk
import random
root = tkinter.Tk()
root.attributes('-fullscreen', True)
root.attributes('-topmost', True)
root.attributes('-transparentcolor', 'black')
width = root.winfo_screenwidth()
height = root.winfo_screenheight()
canvas = tkinter.Canvas(root, width=width, height=height, bg='black', highlightthickness=0)
canvas.pack()
img=Image.open("ghost.png")
ghost_image = ImageTk.PhotoImage(img)
def add_ghost():
    x = random.randint(0, width)
    y = random.randint(0, height)
    canvas.create_image(x, y, image=ghost_image)
    root.after(1000, add_ghost)
    root.protocol("WM_DELETE_WINDOW", lambda: None)
add_ghost()
root.mainloop()