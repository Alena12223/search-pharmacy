import sys
from io import BytesIO

import requests
from PIL import Image

from calculating import calculate_distance
from map_data import get_data

toponym_to_find = " ".join(sys.argv[1:])

geocoder_api_server = "http://geocode-maps.yandex.ru/1.x/"

geocoder_params = {
    "apikey": "8013b162-6b42-4997-9691-77b7074026e0",
    "geocode": toponym_to_find,
    "format": "json"}

response = requests.get(geocoder_api_server, params=geocoder_params)

if not response:
    pass

json_response = response.json()
toponym = json_response["response"]["GeoObjectCollection"]["featureMember"][0]["GeoObject"]
toponym_coodrinates = toponym["Point"]["pos"]
toponym_longitude, toponym_lattitude = toponym_coodrinates.split(" ")

search_api_server = "https://search-maps.yandex.ru/v1/"
api_key = "dda3ddba-c9ea-4ead-9010-f43fbc15c6e3"

address_ll = f"{toponym_longitude},{toponym_lattitude}"

search_params = {
    "apikey": api_key,
    "text": "аптека",
    "lang": "ru_RU",
    "ll": address_ll,
    "type": "biz"
}

response = requests.get(search_api_server, params=search_params)
if not response:
    pass

json_response = response.json()
organization = json_response["features"][0]
point = organization["geometry"]["coordinates"]
lon, lat = point

for_data = organization["properties"]["CompanyMetaData"]
name = for_data.get("name", "Имя не указано")
address = for_data.get("address", "Адрес не указан")
time1 = for_data["Hours"]
time = time1.get("text", "Время не указано")
dist = calculate_distance(toponym_longitude, toponym_lattitude, lon, lat)

print(f"Название аптеки: {name}")
print(f"Адрес аптеки: {address}")
print(f"Время работы аптеки: {time}")
print(f"Расстояние до аптеки: {dist}")

map_params = get_data(toponym_longitude, toponym_lattitude, lon, lat)

apikey = "f3a0fe3a-b07e-4840-a1da-06f18b2ddf13"

map_params = {
    "ll": map_params["ll"],
    "spn": map_params["spn"],
    "apikey": apikey,
    "pt": f"{toponym_longitude},{toponym_lattitude},pm2dgl~{lon},{lat},pm2dgl"
}

map_api_server = "https://static-maps.yandex.ru/v1"
response = requests.get(map_api_server, params=map_params)
im = BytesIO(response.content)
opened_image = Image.open(im)
opened_image.show()
