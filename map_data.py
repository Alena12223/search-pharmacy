def get_data(lon1, lat1, lon2, lat2):

    max_lon = max(float(lon2), float(lon1))
    min_lon = min(float(lon2), float(lon1))
    max_lat = max(float(lat2), float(lat1))
    min_lat = min(float(lat2), float(lat1))

    ll_lon = (max_lon + min_lon) / 2
    ll_lat = (max_lat + min_lat) / 2

    spn_lon = max_lon - min_lon
    spn_lat = max_lat - min_lat

    return {"ll": f"{ll_lon},{ll_lat}",
            "spn": f"{spn_lon},{spn_lat}"}
