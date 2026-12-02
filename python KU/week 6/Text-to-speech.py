import tkinter as tk
from tkinter import messagebox

import pyttsx3


# -----------------------------
# Text-to-Speech Engine
# -----------------------------
engine = pyttsx3.init()

# تنظیم سرعت صدا
engine.setProperty("rate", 150)

# تنظیم بلندی صدا
engine.setProperty("volume", 1.0)


# -----------------------------
# Speak Function
# -----------------------------
def speak_text():
    text = text_box.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    engine.say(text)
    engine.runAndWait()


# -----------------------------
# Stop Function
# -----------------------------
def stop_speaking():
    engine.stop()


# -----------------------------
# Clear Function
# -----------------------------
def clear_text():
    text_box.delete("1.0", tk.END)


# -----------------------------
# Main Window
# -----------------------------
window = tk.Tk()

window.title("Text to Speech")
window.geometry("600x450")
window.resizable(False, False)


# -----------------------------
# Title
# -----------------------------
title_label = tk.Label(
    window,
    text="Text to Speech",
    font=("Arial", 24, "bold")
)

title_label.pack(pady=20)


# -----------------------------
# Instruction
# -----------------------------
instruction_label = tk.Label(
    window,
    text="Enter your text below:",
    font=("Arial", 14)
)

instruction_label.pack(pady=5)


# -----------------------------
# Text Box
# -----------------------------
text_box = tk.Text(
    window,
    height=10,
    width=60,
    font=("Arial", 13),
    wrap=tk.WORD
)

text_box.pack(pady=10)


# -----------------------------
# Buttons Frame
# -----------------------------
button_frame = tk.Frame(window)

button_frame.pack(pady=15)


# Speak Button
speak_button = tk.Button(
    button_frame,
    text="🔊 Speak",
    font=("Arial", 12, "bold"),
    width=12,
    command=speak_text
)

speak_button.grid(row=0, column=0, padx=5)


# Stop Button
stop_button = tk.Button(
    button_frame,
    text="⏹ Stop",
    font=("Arial", 12, "bold"),
    width=12,
    command=stop_speaking
)

stop_button.grid(row=0, column=1, padx=5)


# Clear Button
clear_button = tk.Button(
    button_frame,
    text="🗑 Clear",
    font=("Arial", 12, "bold"),
    width=12,
    command=clear_text
)

clear_button.grid(row=0, column=2, padx=5)


# -----------------------------
# Footer
# -----------------------------
footer_label = tk.Label(
    window,
    text="Python Text-to-Speech Project",
    font=("Arial", 10)
)

footer_label.pack(pady=20)


# -----------------------------
# Run Application
# -----------------------------
window.mainloop()