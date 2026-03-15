import requests

ip = input("Enter IP address: ")

url = f"http://ip-api.com/json/{ip}"

data = requests.get(url).json()

print("Country:", data["country"])
print("City:", data["city"])
print("ISP:", data["isp"])
