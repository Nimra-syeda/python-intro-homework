#Warmup 2: Access Specific JSON Fields
import requests
url = "https://api.agify.io/?name=michael"
response =requests.get(url)
data = response.json()
birthday = data.get("birthday","not available")
print("Name: ",data['name'])
print("Predicted age:",data['age'])
print("Birthday:",birthday)

