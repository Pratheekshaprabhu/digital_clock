from tkinter import *
import time

def update_clock():
    now = time.localtime()
    time_str = time.strftime("%H:%M:%S", now)   # 24-hour standard
    date_str = time.strftime("%d %B %Y | %A", now)
    time_label.config(text=time_str)
    date_label.config(text=date_str)
    root.after(1000, update_clock)

root = Tk()
root.title("Digital Clock")
root.geometry("450x220")
root.resizable(False, False)
root.configure(bg="#111827")  # professional dark theme

time_label = Label(
    root,
    text="",
    font=("Consolas", 56, "bold"),
    fg="#00E5FF",
    bg="#111827"
)
time_label.pack(pady=(35, 5))

date_label = Label(
    root,
    text="",
    font=("Segoe UI", 14),
    fg="#9CA3AF",
    bg="#111827"
)
date_label.pack()

update_clock()
root.mainloop()