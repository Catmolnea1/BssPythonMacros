import time
from tkinter import *
from tkinter import ttk
from g import *

# from macroses import *
import pyautogui as pg
import winsound

from mac import *


run = True

hus = 1.0
def husty():
    image_paths = ['s1.png', 's2.png']
    global hus

    # Number of images found
    num_images = 0

    # Value of the hus variable
    hus = 1.0

    while True:
        # Take a screenshot of the screen
        screenshot = pg.screenshot()

        # Search for each image in the screenshot
        for i, image_path in enumerate(image_paths):

            try:
                pg.locate(image_path, screenshot)
                if position is not None:
                    # Image found
                    # Do something
                    pass
            except pg.ImageNotFoundException:
                # Image not found in the screenshot
                pass
        time.sleep(1)


def macc(mac):
    time.sleep(10)
    for line in mac:
        if line[0] == "sleep":
            time.sleep(line[1] / hus)
        elif line[0] == "press":
            keyboard.press(line[1])
        elif line[0] == "release":
            keyboard.release(line[1])
        elif line[0] == "send":
            keyboard.send(line[1])
        if keyboard.is_pressed("x") or keyboard.is_pressed("ч") or keyboard.is_pressed("Ч") or keyboard.is_pressed("X"):
            global run
            run = False
            winsound.Beep(1000, 1000)
            keyboard.release("a")
            keyboard.release("s")
            keyboard.release("d")
            keyboard.release("w")
            pg.mouseUp()
            break
def macr():
    time.sleep(5)
    keyboard.press("esc")
    time.sleep(0.5)
    keyboard.release("esc")
    keyboard.send("r")
    keyboard.send("enter")
    time.sleep(8)
    keyboard.press("w")
    time.sleep(5)
    keyboard.release("w")
    keyboard.press("d")
    time.sleep(7)
    keyboard.release("d")
    time.sleep(0.5)
    husty()
    if f"{selected_language.get()}" == "Dandelion":
        macc(mac01)
        pg.mouseDown()
        while run:
            macc(mac01_loop)
    elif f"{selected_language.get()}" == "Sunflower":
        macc(mac02)
        pg.mouseDown()
        while run:
            macc(mac02_loop)


wind = Tk()
wind.geometry("500x300")
wind.title("Snake Macro")
wind.config(bg="black")
wind.resizable(width=False, height=False)
icon = PhotoImage(file = "mqaml7s1hvw61.png")
wind.iconphoto(False, icon)

#Вкладки
vkl = ttk.Notebook(wind)
vkl1 = ttk.Frame(vkl)
vkl2 = ttk.Frame(vkl)
vkl3= ttk.Frame(vkl)
vkl.add(vkl1, text ="Поля")
vkl.add(vkl2, text = "Мобоы и боссы")
vkl.add(vkl3, text="Плантеры")

#Вкладка 1

position = {"padx": 6, "pady": 6, "anchor": NW}
languages = ["Dandelion", "Mushroom", "Sunflower", "Rose", "Spider", "Pine tree", "Bamboo", "Blue Flower", "Clover",
             "Strawberry"]
selected_language = StringVar()  # по умолчанию ничего не выборанно

header = ttk.Label(vkl1, text="Выберите поле", width=30,font="Arial 20")
header.pack()
def select():
    header.config(text=f"Выбрано {selected_language.get()}")


for lang in languages:
    lang_btn = ttk.Radiobutton(vkl1, text=lang, value=lang, variable=selected_language, command=select)
    lang_btn.pack(**position)

languages1 = ["Blue Flower", "Clover",
             "Strawberry", "Pineapple", "Stamp Flower", "Mountain Top", "Cactus Field"]
n = 43
position1 = {"padx": 10, "pady": 10, "anchor": N}
for lang1 in languages1:
    lang1_btn = ttk.Radiobutton(vkl1, text=lang1, value=lang1, variable=selected_language, command=select)
    lang1_btn.place(x=100, y=n)
    n = n + 33
"""
lb1 = Label(vkl1, text="Выберите поле", width=12, height=1, font= "Arial 20")
lb1.grid(column=0, row=0)


enabl = IntVar()
chekbut1 = ttk.Checkbutton(vkl1,text="Одуванчиковое", variable = enabl)
chekbut1.place(x=10,y=40)
lb2 = ttk.Label(vkl1, textvariable = enabl)
lb2.place(x=125,y=42)

enabl1 = IntVar()
chekbut2 = ttk.Checkbutton(vkl1,text="Грибное", variable = enabl1)
chekbut2.place(x=10,y=70)
lb2 = ttk.Label(vkl1, textvariable = enabl1)
lb2.place(x=86,y=72)

enabl2 = IntVar()
chekbut3 = ttk.Checkbutton(vkl1,text="Подсолнечное", variable = enabl2)
chekbut3.place(x=10,y=100)
lb3 = ttk.Label(vkl1, textvariable = enabl2)
lb3.place(x=115,y=102)
"""
btn1 = Button(vkl1, text= "Старт", width=5,height=1,font="Arial 20", bg="black", fg = "light gray", relief="groove",
              command=macr)
btn1.place(x=408,y=220)
"""
fr1 = Frame(vkl1, width=1, height=1000, bg="gray")
fr1.place(x=205,y=0)
"""
#Вкладка 2
lb4 = Label(vkl2, text="Фарм мобов", width=13, height=1, font= "Arial 19")
lb4.grid(column=0,row= 0)

enabl3 = IntVar()
chekbut4 = ttk.Checkbutton(vkl2,text="Manties", variable = enabl3)
chekbut4.place(x=10,y=40)
lb4 = ttk.Label(vkl2, textvariable = enabl3)
lb4.place(x=100,y=42)

enabl4 = IntVar()
chekbut5 = ttk.Checkbutton(vkl2,text="Ladybag", variable = enabl4)
chekbut5.place(x=10,y=60)
lb5 = ttk.Label(vkl2, textvariable = enabl4)
lb5.place(x=86,y=62)

enabl5 = IntVar()
chekbut6 = ttk.Checkbutton(vkl2,text="Rhino Beetle", variable = enabl5)
chekbut6.place(x=10,y=80)
lb6 = ttk.Label(vkl2, textvariable = enabl5)
lb6.place(x=115,y=82)

enabl6 = IntVar()
chekbut7 = ttk.Checkbutton(vkl2,text="Spider", variable = enabl6)
chekbut7.place(x=10,y=100)
lb7 = ttk.Label(vkl2, textvariable = enabl6)
lb7.place(x=115,y=102)

fr2 = Frame(vkl2, height=500, width=1, bg="gray")
fr2.place(x=205,y=0)

lb8 = Label(vkl2, text="Фарм боссов", width=13, height=1, font= "Arial 19")
lb8.place(x=230, y=0)

btn1 = Button(vkl2, text= "Старт", width=5,height=1,font="Arial 20", bg="black", fg = "light gray", relief="groove",
              command=macr)
btn1.place(x=408,y=220)

enabl7 = IntVar()
chekbut8 = ttk.Checkbutton(vkl2,text="Comando Chick", variable = enabl7)
chekbut8.place(x=230,y=50)
lb9 = ttk.Label(vkl2, textvariable = enabl7)
lb9.place(x=215,y=52)

enabl8 = IntVar()
chekbut9 = ttk.Checkbutton(vkl2,text="Stamp Snail", variable = enabl8)
chekbut9.place(x=230,y=70)
lb10 = ttk.Label(vkl2, textvariable = enabl8)
lb10.place(x=215,y=72)

enabl9 = IntVar()
chekbut10 = ttk.Checkbutton(vkl2,text="Mondo Chick", variable = enabl9)
chekbut10.place(x=230,y=90)
lb11 = ttk.Label(vkl2, textvariable = enabl9)
lb11.place(x=215,y=92)

enabl10 = IntVar()
chekbut11 = ttk.Checkbutton(vkl2,text="King Beetle", variable = enabl10)
chekbut11.place(x=230,y=110)
lb12 = ttk.Label(vkl2, textvariable = enabl10)
lb12.place(x=215,y=112)

#Вкладка 3

lb13 = Label(vkl3, text="В разработке", width=15, height= 3, font="Arial 30")
lb13.place(x=75,y=70)


vkl.pack(expand=1, fill="both")


wind.mainloop()



