import time
import pyautogui
import keyboard
import winsound
from macroses import *

run = True


def runMacro(macroses):
    for line in macroses:
        if line[0] == "sleep":
            time.sleep(line[1])
        elif line[0] == "press":
            keyboard.press(line[1])
        elif line[0] == "release":
            keyboard.release(line[1])
        if keyboard.is_pressed("x"):
            global run
            run = False
            winsound.Beep(1000, 1000)
            print("Макрос остановлен!")
            start()
            break


def start():
    pyautogui.mouseUp()
    keyboard.release("w")
    keyboard.release("d")
    keyboard.release("s")
    keyboard.release("a")
    print("""Добро пожаловать в Snake Macro! Зажмите X
и не отпускайте до того момента, пока персонаж не остановится.
ПРЕДУПРЕЖДЕНИЕ: Перед использованием убедитесь, что вы
перевели всю пыльцу в мёд.
Категории макроса:
1. Фарм пыльцы
2. Выполнение квестов
3. Убийство мобов""")
    vvod = input("Введите цифру категории: ")
    if vvod == "1":
        vvod2 = input("Введите цифру поля, на которое хотите запустить макрос: ")
        if vvod != "1" and vvod != "2" and vvod != "3" and vvod != "4" and vvod != "5" and vvod != "6" and vvod != "7" \
                and vvod != "8" and vvod != "9" and vvod != "10" and \
                vvod != "11" and vvod != "12" and vvod != "13" and vvod != \
                "14" and vvod != "15":
            print("Пожалуйста, введите правильную цифру поля.")
        print("Макрос запустится через 10 секунд. Откройте Bee Swarm Simulator.")
        time.sleep(10)
        keyboard.send("escape")
        time.sleep(0.3)
        keyboard.send("r")
        time.sleep(0.2)
        keyboard.send("enter")
        time.sleep(8)
        keyboard.press("w")
        time.sleep(5)
        keyboard.release("w")
        keyboard.press("d")
        time.sleep(7)
        keyboard.release("d")
        time.sleep(0.5)
        if vvod2 == "1":
            runMacro(macro01)
            pyautogui.mouseDown()
            while run:
                runMacro(macro01_loop)
        elif vvod2 == "2":
            runMacro(macro02)
            pyautogui.mouseDown()
            while run:
                runMacro(macro02_loop)
    elif vvod == "2":
        exit()
        # placeholder
    elif vvod == "3":
        print("Мобы: ")
        # placeholder
    else:
        print("Пожалуйста, введите правильную цифру.")


start()
