#import requests
#
##Downlaod a web page
#response = requests.get("https://api.github.com")
#print(response.status_code)

#import math
#sq = math.sqrt(16)
#print(sq)

#import requests
#
## We need coordinates to get weather data
#latitude = 48.85   # Paris latitude
#longitude = 2.35   # Paris longitude
#
## Build the API URL with our parameters
#url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
#
## Make the request
#response = requests.get(url)
#data = response.json()
#
#print(data)

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color

