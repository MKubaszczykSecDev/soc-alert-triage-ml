import geoip2.database as geo_db
import geoip2.errors as geo_err

with geo_db.Reader('/home/marcel/projects/soc-alert-triage-ml/data/geoip/GeoLite2-City.mmdb') as reader:
    lookup = reader.city('8.8.8.8')

    print(f"Country: {lookup.country.name}")
    print(f"Country Code: {lookup.country.iso_code}")
    print(f"City: {lookup.city.name}")
