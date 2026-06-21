import requests

print("Привет из Докер-контейнера!!! (код изменился)")
response = requests.get("https://api.github.com")
print(f"Статус ответа GitHub API: {response.status_code}")
