import csv
import math
import urllib.parse
import requests
from .models import FuelStation

class RouteUtils:
    @staticmethod
    def load_fuel_stations():
        stations = []
        try:
            with open('fuel_prices.csv', 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    stations.append(FuelStation(
                        name=row['name'],
                        lat=float(row['lat']),
                        lng=float(row['lng']),
                        price=float(row['price']),
                        address=row['address']
                    ))
        except Exception as e:
            print(f"Error loading fuel stations: {e}")
        return stations

    @staticmethod
    def calculate_distance(lat1, lon1, lat2, lon2):
        R = 3958.8
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = math.sin(dlat/2) * math.sin(dlat/2) + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2) * math.sin(dlon/2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        return R * c

    @staticmethod
    def find_cheapest_station(lat, lng, stations, max_distance=100):  # Increased to 100 miles
        cheapest = None
        min_price = float('inf')
        
        for station in stations:
            dist = RouteUtils.calculate_distance(lat, lng, station.lat, station.lng)
            if dist <= max_distance and station.price < min_price:
                min_price = station.price
                cheapest = station
                
        return cheapest

class MapBoxClient:
    def __init__(self):
        self.access_token = 'pk.eyJ1IjoicmlkaGVzaCIsImEiOiJjbWlsaG9zdm0wbHMwM2VzZGk4MnY2bXcwIn0.lSg1Rm7s_k205z7O83an_w'
        self.base_url = "https://api.mapbox.com/directions/v5/mapbox/driving"

    def get_route(self, start_lng, start_lat, end_lng, end_lat):
        url = f"{self.base_url}/{start_lng},{start_lat};{end_lng},{end_lat}"
        params = {
            'access_token': self.access_token,
            'geometries': 'geojson',
            'overview': 'full'
        }
        try:
            response = requests.get(url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Route API error: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"Route API exception: {e}")
            return None

    def geocode_address(self, address):
        encoded_address = urllib.parse.quote(address)
        url = f"https://api.mapbox.com/geocoding/v5/mapbox.places/{encoded_address}.json"
        params = {
            'access_token': self.access_token,
            'country': 'us',
            'limit': 1
        }
        try:
            response = requests.get(url, params=params)
            if response.status_code == 200:
                data = response.json()
                if data['features']:
                    coords = data['features'][0]['geometry']['coordinates']
                    return coords[1], coords[0]
            else:
                print(f"Geocoding error: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"Geocoding exception: {e}")
        return None, None