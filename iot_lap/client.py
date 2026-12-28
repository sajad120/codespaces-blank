from urllib.request import urlopen
import json

url = "http://127.0.0.1:8000/moisture?value=25"
with urlopen(url) as response:
    data = json.load(response)

print("Moisture:", data["moisture"], "%")
print("Pump:", data["pump"])