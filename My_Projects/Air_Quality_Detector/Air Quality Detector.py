from tkinter import *
from tkinter import ttk
import requests

root = Tk()
root.title("Air Quality Detector")
root.geometry("700x450")
root.configure(bg="lightgreen")

cities = {
    "Tirupati": (13.6288, 79.4192),
    "Kadapa": (14.4673, 78.8242),
    "Hyderabad": (17.3850, 78.4867),
    "Chennai": (13.0827, 80.2707),
    "Bengaluru": (12.9716, 77.5946),
    "Vijayawada": (16.5062, 80.6480),
    "Visakhapatnam": (17.6868, 83.2185),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090)
}

def get_air_quality():
    city = city_box.get()

    if not city:
        result.config(text="Please select a city")
        return

    latitude, longitude = cities[city]

    try:
        url = "https://air-quality-api.open-meteo.com/v1/air-quality"

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "us_aqi"
        }

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()
        quality = data["current"]["us_aqi"]

        if quality <= 50:
            category = "Good"
            color = "green"
        elif quality <= 100:
            category = "Moderate"
            color = "yellow"
        elif quality <= 150:
            category = "Unhealthy for Sensitive Groups"
            color = "orange"
        elif quality <= 200:
            category = "Unhealthy"
            color = "red"
        elif quality <= 300:
            category = "Very Unhealthy"
            color = "purple"
        else:
            category = "Hazardous"
            color = "darkred"

        result.config(
            text=f"{city} Air Quality\n\nAQI: {quality}\n\nCategory: {category}",
            fg=color
        )

    except Exception as e:
        result.config(text="Error: " + str(e), fg="red")


title = Label(
    root,
    text="AIR QUALITY DETECTOR",
    font=("Helvetica", 25, "bold"),
    bg="lightgreen"
)
title.pack(pady=30)

city_label = Label(
    root,
    text="Select Your City",
    font=("Helvetica", 16),
    bg="lightgreen"
)
city_label.pack(pady=10)

city_box = ttk.Combobox(
    root,
    values=list(cities.keys()),
    font=("Helvetica", 14),
    state="readonly"
)
city_box.pack(pady=10)

button = Button(
    root,
    text="CHECK AIR QUALITY",
    command=get_air_quality,
    font=("Helvetica", 14, "bold"),
    bg="green",
    fg="white"
)
button.pack(pady=20)

result = Label(
    root,
    text="Select a city to check air quality",
    font=("Helvetica", 18, "bold"),
    bg="lightgreen"
)
result.pack(pady=20)

root.mainloop()
