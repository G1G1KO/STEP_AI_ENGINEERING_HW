# Travel Itinerary

location = [
    ("Tbilisi", 41.71, 44.82),
    ("batumi", 41.62, 41.63),
    ("Kutaisi", 42.26, 42.71)
]

# 1

for city, X_area, Y_area in location:
    print(f"City: {city}, Latitude: {X_area}, Longitude: {Y_area}")

# 2

city_names = [city for city, X_area, Y_area in location]
print(city_names)