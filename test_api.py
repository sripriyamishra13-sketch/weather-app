import requests

API_KEY = "290be970f54de3971a0b1ac45ef939bf"

url = f"https://api.openweathermap.org/data/2.5/weather?q=Delhi&appid={API_KEY}"

response = requests.get(url)
print(response.json())