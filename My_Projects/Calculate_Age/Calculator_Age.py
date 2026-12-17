import tkinter as tk
from tkinter import messagebox
from datetime import date, datetime
import calendar


def calculate_age():
    name = name_entry.get().strip()
    dob_input = dob_entry.get().strip()

    if not name or not dob_input:
        messagebox.showerror("Error", "Please enter all details!")
        return

    try:
        dob = datetime.strptime(dob_input, "%d-%m-%Y").date()
        today = date.today()

        if dob > today:
            messagebox.showerror("Error", "Date of birth cannot be in the future!")
            return

        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1

            if today.month == 1:
                previous_month = 12
                previous_year = today.year - 1
            else:
                previous_month = today.month - 1
                previous_year = today.year

            days += calendar.monthrange(
                previous_year, previous_month
            )[1]

        if months < 0:
            years -= 1
            months += 12

        total_days = (today - dob).days
        total_months = years * 12 + months

        result_window = tk.Toplevel(root)
        result_window.title("Age Calculator Result")
        result_window.geometry("400x350")
        result_window.configure(bg="#eaf2f8")
        result_window.resizable(False, False)

        tk.Label(
            result_window,
            text="AGE CALCULATION RESULT",
            font=("Arial", 18, "bold"),
            bg="#eaf2f8",
            fg="#154360"
        ).pack(pady=20)

        result_text = (
            f"Name: {name}\n\n"
            f"Date of Birth: {dob.strftime('%d-%m-%Y')}\n\n"
            f"Your Age: {years} Years, {months} Months, {days} Days\n\n"
            f"Total Months: {total_months}\n\n"
            f"Total Days: {total_days}"
        )

        tk.Label(
            result_window,
            text=result_text,
            font=("Arial", 12),
            bg="#eaf2f8",
            fg="#17202a",
            justify="center",
            wraplength=360
        ).pack(pady=10)

        tk.Button(
            result_window,
            text="Close",
            font=("Arial", 11, "bold"),
            bg="#2874a6",
            fg="white",
            command=result_window.destroy
        ).pack(pady=15)

    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Please enter date in DD-MM-YYYY format.\nExample: 23-07-2004"
        )


root = tk.Tk()
root.title("Age Calculator")
root.geometry("450x400")
root.configure(bg="#eaf2f8")
root.resizable(False, False)

tk.Label(
    root,
    text="AGE CALCULATOR",
    font=("Arial", 22, "bold"),
    bg="#eaf2f8",
    fg="#154360"
).pack(pady=25)

tk.Label(
    root,
    text="Enter Your Name",
    font=("Arial", 12),
    bg="#eaf2f8"
).pack(pady=5)

name_entry = tk.Entry(root, font=("Arial", 13), width=28)
name_entry.pack(pady=5)

tk.Label(
    root,
    text="Enter Date of Birth (DD-MM-YYYY)",
    font=("Arial", 12),
    bg="#eaf2f8"
).pack(pady=10)

dob_entry = tk.Entry(root, font=("Arial", 13), width=28)
dob_entry.pack(pady=5)

tk.Button(
    root,
    text="Calculate Age",
    font=("Arial", 13, "bold"),
    bg="#2874a6",
    fg="white",
    width=18,
    command=calculate_age
).pack(pady=30)

root.mainloop()
