import requests

email = input("Enter email: ")

url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"

headers = {
    "User-Agent": "osint-script"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    print("Email found in data breaches!")
else:
    print("No breach found.")
