#Mini-Project — Country Explorer CLI
import os
import requests

url= "https://api.restcountries.com/countries/v5"
response_fields = "names.common,capitals,region,population"
limit_page =100
#Read the API key from environment variable named "api_key"
API_KEY = os.environ.get("api_key")
#Read the API key in the authorization header
headers = {"Authorization": f"Bearer {API_KEY}"} 
#Store the country's data as dictionary in the required format. 
cleaned = []
#Start with the first page.
offset=0
try:
    # keep requesting pages until no more countries remain.
    while True:
        response=requests.get(url,params={"response_fields":response_fields,"limit":limit_page, "offset":offset},headers=headers)
        # Raise an exception if the response has an HTTP error status.
        response.raise_for_status()
        data = response.json()
        countries = data['data']['objects']
        if not countries:
            break
        for country in countries:
            names = country.get('names') or {}
            name = names.get('common') or names.get('official') or "Unknown"
            capital = "N/A"
            capitals = country.get('capitals') or []
            if capitals:
                capital = capitals[0].get('name') or "N/A"
            population = country.get("population", 0)
            if not isinstance(population, int):
                population = 0
            region= country.get('region') or "N/A"
            
            cleaned.append({"name":name,
                           "capital":capital,
                           "region":region,
                           "population":population})
        if len(countries)< limit_page:
            break     
        offset += limit_page
except requests.RequestException as e:
    print(f"Could not fetch country data:{e}")
else:
    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == "1":
            search_text = input("Search: ").strip().casefold()
            match = [country for country in cleaned if search_text in country['name'].casefold()]
            if match:
                for country in match:
                    print(f"{country['name']} — Capital:{country['capital']} |Region: {country['region']} | Population: {country['population']:,}")
            else:
                print("No countries found.")
                
        elif choice == "2":
            region_text =input("Enter the region(eg.Asia,Africa,Europe): ").strip().casefold()
            match =[country for country in cleaned if country['region'].casefold() == region_text]        
            match.sort(key=lambda  country:country['population'],reverse=True)
            if match:
                for country in match:
                    print(f"{country['name']}— Capital:{country['capital']} |Region: {country['region']} | Population: {country['population']:,}")
            else:
                print("No country found in that region.")
        elif choice == "3":
            print("Good bye!")
            break
        else:
            print("Invalid input.Try again.")