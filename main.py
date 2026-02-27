import requests
from show_map import show_map_image

search_api_server = "https://search-maps.yandex.ru/v1/"
api_key = "dda3ddba-c9ea-4ead-9010-f43fbc15c6e3"
address_ll = "37.588392,55.734036"

params = {
    "apikey": api_key,
    "text": "аптека",
    "lang": "ru-RU",
    "ll": address_ll,
    "spn": "10, 10",
    "results": 10,
    "type": "biz"
}

response = requests.get(search_api_server, params=params)
json_res = response.json()

all_businesses = json_res["features"]
business_count = len(all_businesses)
businesses_coords = []
for i in range(business_count):
    business_data = json_res["features"][i]

    pharmacy_data = business_data["properties"]["CompanyMetaData"]
    point_type = "pmgnm"
    pharmacy_work_time = pharmacy_data.get("Hours", {}).get("Availabilities", [])
    if not pharmacy_work_time or pharmacy_work_time[0].get("Everyday", None) is None:
        point_type = "pmgrm"
    elif not pharmacy_work_time[0]["Everyday"]:
        point_type = "pmblm"

    cur_coords = business_data["geometry"]["coordinates"]
    businesses_coords.append(f"{cur_coords[0]},{cur_coords[1]},{point_type}")

show_map_image(businesses_coords)