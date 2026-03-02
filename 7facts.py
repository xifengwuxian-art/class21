import requests

url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

def get_facts():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know? {fact_data['text']}")
    else:
        print("Did you know? We just failed to fetch fact!")

while True:
    user_input = input("Welcome to random fact generator! Press enter to get random fact or press 'q' to quit.")
    if user_input.lower() == "q":
        break
    get_facts()