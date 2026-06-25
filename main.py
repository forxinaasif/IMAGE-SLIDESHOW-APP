from itertools import cycle
from PIL import Image, ImageTk
import time
import tkinter as tk

root=tk.Tk()
root.title("IMAGE SLIDESHOW VIEWER")

#list of image path 

image_paths = [ 
    r"C:\python 2026\IMAGE SLIDESHOW APP\zenitsu-agatsuma-3840x2160-24472.png",
    r"C:\python 2026\IMAGE SLIDESHOW APP\white-owl-cute-3840x2160-23901.jpg",
    r"C:\python 2026\IMAGE SLIDESHOW APP\maltese-dog-cute-3840x2160-23897.jpg",
    r"C:\python 2026\IMAGE SLIDESHOW APP\goku-perfected-3840x2160-25454.jpg",
    r"C:\python 2026\IMAGE SLIDESHOW APP\cute-cartoon-purple-3840x2160-23898.jpg",
    r"C:\python 2026\IMAGE SLIDESHOW APP\beaver-cute-cartoon-3840x2160-23900.jpg",
    r"C:\python 2026\IMAGE SLIDESHOW APP\5818544-3840x2160-desktop-hd-laptop-background-image.jpg"
]


# resize the images to 1080x1080

image_size = (1080,1080)
images = [Image.open(path).  resize(image_size)for path in image_paths]
photo_images= [ImageTk.PhotoImage(image) for image in images]

label = tk.Label(root)
label.pack()

def update_image():
    for photo_image in photo_images:
        label.config(image=photo_image)
        label.update()
        time.sleep(3)

slideshow = cycle(photo_images)

def start_slideshow():
    for _ in range (len(image_paths)):
         update_image()

play_button =  tk.Button(root, text= 'play sideshow', command= start_slideshow)
play_button.pack()

root.mainloop()

    