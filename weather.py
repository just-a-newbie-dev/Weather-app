import urllib.request
import json

url = "https://api.open-meteo.com/v1/forecast?latitude=12.9716&longitude=77.5946&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code&timezone=Asia/Kolkata"

def get_condition(code):
    if code == 0:   return "Clear Sky"
    if code <= 2:   return "Partly Cloudy"
    if code == 3:   return "Overcast"
    if code <= 49:  return "Foggy"
    if code <= 59:  return "Drizzle"
    if code <= 69:  return "Rainy"
    if code <= 84:  return "Rain Showers"
    if code <= 94:  return "Thunderstorm"
    return "Unknown"

response = urllib.request.urlopen(url)
data = json.loads(response.read())
c = data["current"]

print("Bengaluru Weather")
print("-----------------")
print("Temperature :", c["temperature_2m"], "C")
print("Condition   :", get_condition(c["weather_code"]))
print("Humidity    :", c["relative_humidity_2m"], "%")
print("Wind        :", c["wind_speed_10m"], "km/h")
