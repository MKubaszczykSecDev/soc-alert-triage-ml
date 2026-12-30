import ipaddress
import math
from datetime import datetime

import geoip2.database as geo_db
import geoip2.errors as geo_err


def is_private_ip(ip_str):
    try:
        ip = ipaddress.ip_address(ip_str)
        return ip.is_private
    except ValueError:
        return None


def lookup_geo(reader, ip_str):
    try:
        lookup = reader.city(ip_str)
    except geo_err.AddressNotFoundError:
        return None

    return {
        "country": lookup.country.name,
        "country_code": lookup.country.iso_code,
        "city": lookup.city.name,
        "lat": lookup.location.latitude,
        "lon": lookup.location.longitude,
    }


def haversine_km(lat1, lon1, lat2, lon2):
    if None in (lat1, lon1, lat2, lon2):
        return None

    lat1, lon1 = math.radians(lat1), math.radians(lon1)
    lat2, lon2 = math.radians(lat2), math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    R = 6371

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    d = R * c
    return d

def enrich_event(reader, event, user_state, speed_threshold_kmh=900):
    result = {

        #Original fields
        "user": event["user"],
        "ip": event["ip"],
        "timestamp": event["timestamp"],

        #IP Check
        "ip_status": None,

        #Geo fields
        "country": None,
        "country_code": None,
        "city": None,
        "lat": None,
        "lon": None,

        #Travel fields
        "distance_km": None,
        "time_diff_hours": None,
        "speed_kmh": None,
        "is_impossible_travel": False}

    is_priv = is_private_ip(event["ip"])

    if is_priv is None:
        result["ip_status"] = "INVALID"
        return result
    elif is_priv is True:
        result["ip_status"] = "PRIVATE"
        return result
    else:
        result["ip_status"] = "VALID_PUBLIC"

    geo = lookup_geo(reader, event["ip"])
    if geo is None:
        return result

    result["country"] = geo["country"]
    result["country_code"] = geo["country_code"]
    result["city"] = geo["city"]
    result["lat"] = geo["lat"]
    result["lon"] = geo["lon"]

    login_time = datetime.fromisoformat(event["timestamp"])

    prev = user_state.get(event["user"])
    if prev is not None:
        result["distance_km"] = haversine_km(prev["lat"], prev["lon"], geo["lat"], geo["lon"])
        result["time_diff_hours"] = (login_time - prev["time"]).total_seconds() / 3600

        if result["distance_km"] is not None and result["time_diff_hours"] > 0:
            result["speed_kmh"] = result["distance_km"] / result["time_diff_hours"]
            if result["speed_kmh"] > speed_threshold_kmh:
                result["is_impossible_travel"] = True

    user_state[event["user"]] = {
        "city": result["city"],
        "ip": result["ip"],
        "lat": result["lat"],
        "lon": result["lon"],
        "time": login_time,}

    return result


if __name__ == "__main__":

    user_state = {}

    events = [
        {"user": "marcel", "ip": "192.168.0.10", "timestamp": "2026-12-30T12:00:00"},
        {"user": "marcel", "ip": "5.151.135.60", "timestamp": "2026-12-30T12:30:00"},
        {"user": "marcel", "ip": "999.123.765.54", "timestamp": "2026-12-30T13:00:00"},
        {"user": "marcel", "ip": "8.8.8.8", "timestamp": "2026-12-30T13:30:00"},
    ]

    with geo_db.Reader(
        "/home/marcel/projects/soc-alert-triage-ml/data/geoip/GeoLite2-City.mmdb"
    ) as reader:
        for login in events:
            result = enrich_event(reader, login, user_state)
            print(result)
