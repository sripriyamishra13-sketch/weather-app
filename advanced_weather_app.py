import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
import io
import geocoder
import matplotlib.pyplot as plt

API_KEY = "YOUR_API_KEY"


# ===============================
# Helper Functions
# ===============================

def get_location():
    try:
        g = geocoder.ip('me')
        city_entry.delete(0, tk.END)
        city_entry.insert(0, g.city)
    except:
        messagebox.showerror("Error", "Unable to detect location")


def fetch_weather(city, unit):
    unit_param = "metric" if unit == "C" else "imperial"

    # Current Weather
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units={unit_param}"
    res = requests.get(url).json()

    if res["cod"] != 200:
        messagebox.showerror("Error", "City not found")
        return None

    # Forecast
    forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units={unit_param}"
    forecast = requests.get(forecast_url).json()

    return res, forecast


def show_weather():
    city = city_entry.get()
    unit = unit_var.get()

    data = fetch_weather(city, unit)
    if not data:
        return

    current, forecast = data

    temp = current["main"]["temp"]
    desc = current["weather"][0]["description"]
    wind = current["wind"]["speed"]
    icon = current["weather"][0]["icon"]

    symbol = "°C" if unit == "C" else "°F"

    result_label.config(
        text=f"{city}\nTemp: {temp}{symbol}\n{desc}\nWind: {wind}"
    )

    # Load icon
    icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"
    img_data = requests.get(icon_url).content
    img = Image.open(io.BytesIO(img_data))
    img = ImageTk.PhotoImage(img)

    icon_label.config(image=img)
    icon_label.image = img

    show_chart(forecast, unit)


def show_chart(forecast, unit):
    temps = []
    times = []

    for item in forecast["list"][:8]:
        temps.append(item["main"]["temp"])
        times.append(item["dt_txt"][11:16])

    plt.figure()
    plt.plot(times, temps)
    plt.title("Next Hours Forecast")
    plt.xlabel("Time")
    plt.ylabel(f"Temp °{unit}")
    plt.show()


# ===============================
# GUI
# ===============================

root = tk.Tk()
root.title("Advanced Weather App")
root.geometry("400x400")

tk.Label(root, text="City").pack()

city_entry = tk.Entry(root)
city_entry.pack()

tk.Button(root, text="Use My Location", command=get_location).pack(pady=5)

# Unit Switch
unit_var = tk.StringVar(value="C")
tk.Radiobutton(root, text="Celsius", variable=unit_var, value="C").pack()
tk.Radiobutton(root, text="Fahrenheit", variable=unit_var, value="F").pack()

tk.Button(root, text="Get Weather", command=show_weather).pack(pady=10)

icon_label = tk.Label(root)
icon_label.pack()

result_label = tk.Label(root, font=("Arial", 12))
result_label.pack()

root.mainloop()