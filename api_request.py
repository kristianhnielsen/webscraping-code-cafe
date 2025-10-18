import requests

api_base_url = "https://api.digital.rema1000.dk/api/v3/products/"
product_id = "304000"
filters = "?include=declaration,nutrition_info,declaration,warnings,gpsr,department,produce,surface_treatment"
response = requests.get(f"{api_base_url}{product_id}{filters}")
data = response.json()

print(data)
