import math

#//// lat1, lon1, lat2, lon2

lat1, lon1 = math.radians(55.9533), math.radians(-3.1883)
lat2, lon2 = math.radians(52.2297), math.radians(21.0122)

#delta - change
dlat = lat2 - lat1
dlon = lon2 - lon1

R = 6371

#Harversine Formula
a = (
    math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2 ) ** 2
)

# Calculating c
c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

#Calculating d
d = R * c

print(f"Distance in Kilometers: {d:.2f}km(s)")
