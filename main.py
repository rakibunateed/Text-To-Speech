import tkinter as tk
from tkinter import *
from tkinter import filedialog
from tkinter.ttk import Combobox
import pyttsx3
import os
import threading

root = Tk()
root.title("Text to Speech")
root.geometry("900x450+200+200")
root.resizable(False, False)
root.configure(bg="#305065")

# --- SPEAK FUNCTION ---
def speaknow():
    def run():
        text = text_area.get(1.0, END).strip()
        if not text:
            return

        gender = gender_combobox.get()
        speed = speed_combobox.get()

        # New engine each time
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')

        # Voice selection
        if gender == 'Male':
            engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voices[1].id)

        # Speed control
        if speed == "Fast":
            engine.setProperty('rate', 250)
        elif speed == "Normal":
            engine.setProperty('rate', 150)
        else:
            engine.setProperty('rate', 60)

        engine.say(text)
        engine.runAndWait()
        engine.stop()

    threading.Thread(target=run).start()

# --- DOWNLOAD FUNCTION ---
def download():
    def run():
        text = text_area.get(1.0, END).strip()
        if not text:
            return

        gender = gender_combobox.get()
        speed = speed_combobox.get()

        engine = pyttsx3.init()
        voices = engine.getProperty('voices')

        if gender == 'Male':
            engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voices[1].id)

        if speed == "Fast":
            engine.setProperty('rate', 250)
        elif speed == "Normal":
            engine.setProperty('rate', 150)
        else:
            engine.setProperty('rate', 60)

        path = filedialog.askdirectory()
        if path:
            os.chdir(path)
            engine.save_to_file(text, 'text.mp3')
            engine.runAndWait()
            engine.stop()

    threading.Thread(target=run).start()

# --- ICON ---
try:
    image_icon = PhotoImage(file="speak.png")
    root.iconphoto(False, image_icon)
except:
    pass  # If no icon file is found

# --- TOP FRAME ---
Top_frame = Frame(root, bg="white", width=900, height=100)
Top_frame.place(x=0, y=0)

try:
    Logo = PhotoImage(file="speaker logo.png")
    Label(Top_frame, image=Logo, bg="white").place(x=10, y=5)
except:
    pass

Label(Top_frame, text="TEXT TO SPEECH", font="arial 20 bold", bg="white", fg="black").place(x=100, y=30)

# --- TEXT AREA ---
text_area = Text(root, font=("Roboto", 20), bg="white", relief=GROOVE, wrap=WORD)
text_area.place(x=10, y=150, width=500, height=250)

# --- LABELS ---
Label(root, text="VOICE", font="arial 15 bold", bg="#305065", fg="white").place(x=580, y=160)
Label(root, text="SPEED", font="arial 15 bold", bg="#305065", fg="white").place(x=760, y=160)

# --- COMBOBOXES ---
gender_combobox = Combobox(root, values=['Male', 'Female'], font="arial 14", state='readonly', width=10)
gender_combobox.place(x=550, y=200)
gender_combobox.set('Male')

speed_combobox = Combobox(root, values=['Fast', 'Normal', 'Slow'], font="arial 14", state='readonly', width=10)
speed_combobox.place(x=730, y=200)
speed_combobox.set('Normal')

# --- BUTTONS ---
try:
    imageicon = PhotoImage(file="speak.png")
    btn = Button(root, text="Speak", compound=LEFT, image=imageicon, width=130, font="arial 14 bold", command=speaknow)
except:
    btn = Button(root, text="Speak", width=130, font="arial 14 bold", command=speaknow)
btn.place(x=550, y=280)

try:
    imageicon2 = PhotoImage(file="download.png")
    save = Button(root, text="Save", compound=RIGHT, image=imageicon2, width=130, bg="#39c790", font="arial 14 bold", command=download)
except:
    save = Button(root, text="Save", width=130, bg="#39c790", font="arial 14 bold", command=download)
save.place(x=730, y=280)

root.mainloop()
