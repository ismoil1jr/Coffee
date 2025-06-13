import requests

response = requests.get("https://api.kun.uz/news/")
data = response.json()
print(data)


