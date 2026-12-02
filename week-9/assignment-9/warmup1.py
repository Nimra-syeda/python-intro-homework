import requests
url = "https://api.agify.io/?name=michael"
response= requests.get(url)
#Display the API's HTTP status code
print(f"Status code: {response.status_code}")
#
data = response.json()
print(data)