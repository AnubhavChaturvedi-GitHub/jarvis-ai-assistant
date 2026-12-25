# The weather from open-meteo.com: free, no key.
import requests

SKY = {0: "clear sky", 1: "mostly clear", 2: "some clouds", 3: "cloudy", 45: "fog", 48: "freezing fog",
       51: "light drizzle", 53: "drizzle", 55: "strong drizzle", 56: "freezing drizzle", 57: "freezing drizzle",
       61: "light rain", 63: "rain", 65: "heavy rain", 66: "freezing rain", 67: "freezing rain",
       71: "light snow", 73: "snow", 75: "heavy snow", 77: "snow grains", 80: "light showers", 81: "showers",
       82: "heavy showers", 85: "snow showers", 86: "heavy snow showers", 95: "a thunderstorm",
       96: "a thunderstorm with hail", 99: "a thunderstorm with heavy hail"}


def get_weather_by_address(address):
    address = address.strip(" .?!")
    if not address:
        return "For which place? Say for example: check weather in Delhi."
    try:
        places = requests.get("https://geocoding-api.open-meteo.com/v1/search", timeout=15,
                              params={"name": address, "count": 1}).json().get("results")
        if not places:
            return f"I do not know a place called {address}."
        place = places[0]
        now = requests.get("https://api.open-meteo.com/v1/forecast", timeout=15, params={
            "latitude": place["latitude"], "longitude": place["longitude"],
            "current": "temperature_2m,weather_code"}).json()["current"]
    except (requests.RequestException, KeyError, ValueError):
        return "I cannot reach the weather service right now."
    where = ", ".join(x for x in (place["name"], place.get("country")) if x)
    return f"{where}: {round(now['temperature_2m'])} degrees, {SKY.get(now['weather_code'], 'mixed weather')}."
