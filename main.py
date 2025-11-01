from tkinter import *
import math
import time
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
clock = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps
    window.after_cancel(clock)
    timer.config(text="Timer", fg=GREEN)
    canvas.itemconfig(timer_text, text="00:00")
    check["text"] = ""
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    reps += 1
    work_time = WORK_MIN * 60
    short_break = SHORT_BREAK_MIN * 60
    long_break= LONG_BREAK_MIN * 60
    if reps % 8 == 0:
        counter(long_break)
        timer["text"] = "Break"
        timer["fg"] = RED
    if reps % 2 == 0:
        check["text"] += "✔"
        counter(short_break)
        timer["text"] = "Break"
        timer["fg"] = PINK
    else:
        counter(work_time)
        timer["text"] = "Work!"
        timer["fg"] = GREEN

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

def counter(count):

    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    if count > 0:
        global clock
        clock = window.after(1000, counter, count - 1)
    else:
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(background=YELLOW, padx=100, pady=50)


canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
pomodoro_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=pomodoro_img)

timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column= 1, row= 1)

timer = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 30, "bold"))
timer.grid(column= 1, row= 0)

start = Button(text="Start", bg=GREEN, font=(FONT_NAME, 10, "bold"), highlightthickness=0, command=start_timer)
start.grid(column= 0, row= 2)

reset = Button(text="Reset", bg=GREEN, font=(FONT_NAME, 10, "bold"), highlightthickness=0, command=reset_timer)
reset.grid(column= 2, row= 2)

check = Label(text="", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 10, "bold"))
check.grid(column= 1, row= 3)





window.mainloop()