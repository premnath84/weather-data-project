import requests

api_url = "http://api.weatherstack.com/current?access_key=84a4d71a74e773dbc02d862eba2883e5&query=New York"

# fetch data from api
def fetch_data():
    response = requests.get(api_url)
    print(response.json())

fetch_data()

