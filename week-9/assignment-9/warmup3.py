# Warmup 3: Loop Through a JSON List
import os
import requests
url ="https://api.restcountries.com/countries/v5/region/Europe"
params ="response_fields=names.common,population"
#Read the API key from environment variable named "api_key"
API_KEY = os.environ.get("api_key")
#Read the API key in the authorization header
headers = {"Authorization": f"Bearer {API_KEY}"}

response = requests.get(url,params=params,headers=headers)
countries= response.json()
print(countries)
# for item in countries['data']['objects'][:10]:
#     print(item['names']['common'])