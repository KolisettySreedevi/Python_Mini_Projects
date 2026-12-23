import tkinter as tk
from tkinter import messagebox
import datetime
import subprocess

root = tk.Tk()
root.title("Alarm Clock")
root.geometry("430x500")
root.resizable(False, False)
root.configure(bg="#101827")

alarm_time = None
alarm_active = False
alarm_process = None

def update_clock():
    current = datetime.datetime.now().strftime("%I:%M:%S %p")
    clock_label.config(text=current)
    root.after(1000, update_clock)

def set_alarm():
    global alarm_time, alarm_active

    selected_time = f"{hour.get()}:{minute.get()}:{second.get()}"

    try:
        now = datetime.datetime.now()
        target = datetime.datetime.strptime(
            selected_time, "%H:%M:%S"
        ).time()

        alarm_time = datetime.datetime.combine(now.date(), target)

        if alarm_time <= now:
            alarm_time += datetime.timedelta(days=1)

        alarm_active = True

        status_label.config(
            text=f"Alarm set for {selected_time}",
            fg="#34D399"
        )

        check_alarm()

    except ValueError:
        messagebox.showerror("Error", "Invalid alarm time")

def check_alarm():
    global alarm_active

    if not alarm_active or alarm_time is None:
        return

    if datetime.datetime.now() >= alarm_time:
        status_label.config(
            text="WAKE UP! ALARM IS RINGING!",
            fg="#F87171"
        )
        play_sound()
        return

    root.after(500, check_alarm)

def play_sound():
    global alarm_process

    if not alarm_active:
        return

    try:
        alarm_process = subprocess.Popen([
            "afplay",
            "/System/Library/Sounds/Glass.aiff"
        ])
    except Exception:
        status_label.config(text="Unable to play sound", fg="red")
        return

    root.after(2500, play_sound)

def stop_alarm():
    global alarm_active, alarm_process, alarm_time

    alarm_active = False
    alarm_time = None

    if alarm_process is not None:
        if alarm_process.poll() is None:
            alarm_process.terminate()

        alarm_process = None

    status_label.config(
        text="Alarm stopped",
        fg="#60A5FA"
    )

# Heading
title_label = tk.Label(
    root,
    text="ALARM CLOCK",
    font=("Helvetica", 25, "bold"),
    bg="#101827",
    fg="white"
)
title_label.pack(pady=(25, 10))

# Current time
current_label = tk.Label(
    root,
    text="CURRENT TIME",
    font=("Helvetica", 11, "bold"),
    bg="#101827",
    fg="#94A3B8"
)
current_label.pack(pady=(10, 5))

clock_label = tk.Label(
    root,
    text="00:00:00 AM",
    font=("Helvetica", 32, "bold"),
    bg="#101827",
    fg="#38BDF8"
)
clock_label.pack(pady=5)

# Alarm selection heading
select_label = tk.Label(
    root,
    text="SET YOUR ALARM",
    font=("Helvetica", 14, "bold"),
    bg="#101827",
    fg="white"
)
select_label.pack(pady=(25, 12))

# Time selection
frame = tk.Frame(root, bg="#101827")
frame.pack()

hours = [f"{i:02d}" for i in range(24)]
minutes = [f"{i:02d}" for i in range(60)]
seconds = [f"{i:02d}" for i in range(60)]

hour = tk.StringVar(value="00")
minute = tk.StringVar(value="00")
second = tk.StringVar(value="00")

for variable, values in [
    (hour, hours),
    (minute, minutes),
    (second, seconds)
]:
    menu = tk.OptionMenu(frame, variable, *values)
    menu.config(
        font=("Helvetica", 15, "bold"),
        bg="#263449",
        fg="white",
        activebackground="#334966",
        activeforeground="white",
        width=5,
        relief="flat",
        highlightthickness=0
    )
    menu["menu"].config(
        bg="#263449",
        fg="white",
        activebackground="#38BDF8"
    )
    menu.pack(side="left", padx=7)

# Set Alarm Button
set_button = tk.Button(
    root,
    text="SET ALARM",
    font=("Helvetica", 13, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    width=20,
    relief="flat",
    command=set_alarm
)
set_button.pack(pady=(30, 12), ipady=7)

# Stop Alarm Button
stop_button = tk.Button(
    root,
    text="STOP ALARM",
    font=("Helvetica", 13, "bold"),
    bg="#DC2626",
    fg="white",
    activebackground="#B91C1C",
    activeforeground="white",
    width=20,
    relief="flat",
    command=stop_alarm
)
stop_button.pack(pady=5, ipady=7)

# Status
status_label = tk.Label(
    root,
    text="No alarm set",
    font=("Helvetica", 12, "bold"),
    bg="#101827",
    fg="#94A3B8"
)
status_label.pack(pady=20)

update_clock()

root.mainloop()
