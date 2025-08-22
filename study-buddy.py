import tkinter as tk
import requests
import html
from datetime import datetime

# -------------------- TIMER LOGIC --------------------
timer_running = False
time_left = 25 * 60   # default 25 min

def update_time():
    now = datetime.now()
    current_time = now.strftime("%d-%m-%Y %H:%M:%S")
    time_label.config(text=current_time)
    time_label.after(1000, update_time)

def update_timer():
    global time_left, timer_running
    if timer_running and time_left > 0:
        mins, secs = divmod(time_left, 60)
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        time_left -= 1
        root.after(1000, update_timer)
    elif time_left == 0:
        timer_label.config(text="Time's Up!")

def start_timer():
    global timer_running
    if not timer_running:
        timer_running = True
        update_timer()

def pause_timer():
    global timer_running
    timer_running = False

def reset_timer():
    global timer_running, time_left
    timer_running = False
    time_left = default_minutes * 60
    timer_label.config(text=f"{default_minutes:02d}:00")

def set_timer():
    global time_left, default_minutes, timer_running
    try:
        mins = int(entry.get())
        if mins <= 0:
            raise ValueError
        default_minutes = mins
        time_left = mins * 60
        timer_running = False
        timer_label.config(text=f"{mins:02d}:00")
    except:
        timer_label.config(text="Invalid Input!")

# -------------------- QUOTES (API) --------------------
def fetch_quote():
    try:
        url = "https://zenquotes.io/api/random"
        res = requests.get(url, timeout=5).json()
        q = html.unescape(res[0]["q"])
        a = html.unescape(res[0]["a"])
        quote_label.config(text=f"“{q}”\n\n- {a}")
    except:
        quote_label.config(text="⚠️ Could not fetch quote, check internet!")
    root.after(300000, fetch_quote)

# -------------------- GUI SETUP --------------------
root = tk.Tk()
root.title("Smart Study Partner")
root.geometry("400x600")
root.configure(bg="#e0f7fa")  # soft gradient background color

default_minutes = 25

# Date-Time Label
time_label = tk.Label(root, font=("Helvetica", 11, "bold"), fg="#006064", bg="#e0f7fa")
time_label.pack(pady=5)
update_time()

# Canvas Header with gradient-like effect
canvas = tk.Canvas(root, width=400, height=200, highlightthickness=0)
canvas.pack()
canvas.create_rectangle(0, 0, 400, 200, fill="#80deea", outline="")
canvas.create_oval(50, 30, 350, 180, fill="#4dd0e1", outline="")
canvas.create_text(200, 100, text="Study Buddy", font=("Helvetica", 14, "bold"), fill="#004d40")

# Timer Label
timer_label = tk.Label(root, text="25:00", font=("Helvetica", 30, "bold"), fg="#00796b", bg="#e0f7fa")
timer_label.pack(pady=10)

# Custom Time Entry
entry_frame = tk.Frame(root, bg="#e0f7fa")
entry_frame.pack(pady=5)
tk.Label(entry_frame, text="⏱ Set Minutes:", font=("Helvetica", 10, "bold"), fg="#004d40", bg="#e0f7fa").pack(side="left", padx=5)
entry = tk.Entry(entry_frame, width=5, justify="center", font=("Helvetica", 10))
entry.insert(0, "25")
entry.pack(side="left")
tk.Button(entry_frame, text="Set", command=set_timer, bg="#26a69a", fg="white", font=("Helvetica", 9, "bold"), relief="raised", bd=3).pack(side="left", padx=5)

# -------------------- IMAGE BUTTONS --------------------
btn_frame = tk.Frame(root, bg="#e0f7fa")
btn_frame.pack(pady=10)

rabbit_img = tk.PhotoImage(file="rabbit1.png").subsample(5, 5)
turtle_img = tk.PhotoImage(file="turtle.png").subsample(5, 5)

tk.Button(btn_frame, image=rabbit_img, text=" Start", compound="left", command=start_timer, bg="#26a69a", fg="white", font=("Helvetica", 10, "bold"), relief="raised", bd=3).pack(side="left", padx=5)
tk.Button(btn_frame, image=turtle_img, text=" Pause", compound="left", command=pause_timer, bg="#ffb74d", fg="white", font=("Helvetica", 10, "bold"), relief="raised", bd=3).pack(side="left", padx=10)
tk.Button(btn_frame, text="Reset", command=reset_timer, width=7, bg="#ef5350", fg="white", font=("Helvetica", 10, "bold"), relief="raised", bd=3).pack(side="left", padx=5)

# -------------------- QUOTES SECTION --------------------
quote_label = tk.Label(root, text="Fetching motivational quote...", wraplength=350, justify="center", font=("Helvetica", 10, "italic"), fg="#006064", bg="#e0f7fa", pady=20)
quote_label.pack(expand=True)

# Load first quote
fetch_quote()

root.mainloop()