
import requests

url = "https://pokeapi.co/api/v2/pokemon/pikachu"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()

        print("Name:", data["name"])
        print("Height:", data["height"])
        print("Weight:", data["weight"])

    else:
        print("Request Failed")

except requests.exceptions.RequestException as e:
    print("Error:", e)
