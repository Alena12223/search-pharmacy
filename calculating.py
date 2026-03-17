def calculate_distance(lon1, lat1, lon2, lat2):

    # Взяла из интернета формулу ( а вроде я ее и сама помню)) ):  d = √[(x₂ — x₁)² + (y₂ — y₁)²]
    distance = (((float(lon2) - float(lon1)) ** 2 + (float(lat2) - float(lat1)) ** 2) ** 0.5) * 111000
    return distance
