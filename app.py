import random
import tkinter as tk
from pathlib import Path

CITIES = [
    "New York, NY",
    "Los Angeles, CA",
    "Chicago, IL",
    "Houston, TX",
    "Phoenix, AZ",
    "Miami, FL",
    "Seattle, WA",
    "Denver, CO",
    "Atlanta, GA",
    "Boston, MA",
]

FORECASTS = [
    "Sunny with clear skies.",
    "Partly cloudy and mild.",
    "Overcast with a chance of showers.",
    "Light rain throughout the afternoon.",
    "Thunderstorms likely in the evening.",
    "Hot and humid with heat index warnings.",
    "Cool and breezy with scattered clouds.",
    "Snow flurries with light accumulation.",
    "Foggy in the morning, clearing by noon.",
    "Windy with falling temperatures.",
]

def get_random_forecast():
    city = random.choice(CITIES)
    forecast = random.choice(FORECASTS)
    return f"Weather in {city}: {forecast}"

def on_button_click():
    message = get_random_forecast()
    forecast_label.config(text=message)

# --- GUI setup ---
root = tk.Tk()
root.title("Random US Weather")

# Try to load the logo image
logo_path = Path(__file__).parent / "assets" / "logo.png"
logo_image = None

if logo_path.exists():
    try:
        logo_image = tk.PhotoImage(file=str(logo_path))
        logo_label = tk.Label(root, image=logo_image)
        logo_label.pack(pady=10)
    except Exception as e:
        print(f"Could not load logo: {e}")

# Main label
forecast_label = tk.Label(root, text="Click the button for a random forecast!", pady=20)
forecast_label.pack()

# Button
button = tk.Button(root, text="Get Forecast", command=on_button_click, padx=10, pady=5)
button.pack()

root.mainloop()