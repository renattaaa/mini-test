import urllib.request
import json
import sys
from datetime import datetime

def get_weather_forecast(api_key):
    city = "Jakarta"
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        sys.exit(1)

    # Group by date, pick one entry per day (closest to noon)
    daily = {}
    for item in data["list"]:
        date_str = item["dt_txt"].split(" ")[0]
        time_str = item["dt_txt"].split(" ")[1]
        if date_str not in daily:
            daily[date_str] = item
        else:
            current_hour = int(daily[date_str]["dt_txt"].split(" ")[1].split(":")[0])
            new_hour = int(time_str.split(":")[0])
            if abs(new_hour - 12) < abs(current_hour - 12):
                daily[date_str] = item

    # Print next 5 days
    print("Weather Forecast:")
    for i, (date_str, item) in enumerate(sorted(daily.items())):
        if i >= 5:
            break
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        day_label = dt.strftime("%a, %d %b %Y")
        temp = item["main"]["temp"]
        print(f"{day_label}: {temp:.2f}°C")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python task2.py <your_api_key>")
        sys.exit(1)
    get_weather_forecast(sys.argv[1])