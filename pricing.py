"""
Prices and travel rules shared by the Travel, Stay, Food and Payment pages.

* allowed_transport() gives only the vehicles that make sense for a trip
  (e.g. going abroad = Aeroplane only).
* transport_cost() prices the trip from the real distance between the two
  cities, so what the user sees while booking is what is charged.
* stay_level() / food_level() make hotels and meals cost more in expensive
  countries.

All amounts are in Indian Rupees (INR).
"""

import math

# city : (state, country, latitude, longitude)
CITIES = {
    "Bengaluru": ("Karnataka", "India", 12.9716, 77.5946),
    "Mysuru": ("Karnataka", "India", 12.2958, 76.6394),
    "Mangaluru": ("Karnataka", "India", 12.9141, 74.8560),
    "Kochi": ("Kerala", "India", 9.9312, 76.2673),
    "Thiruvananthapuram": ("Kerala", "India", 8.5241, 76.9366),
    "Kozhikode": ("Kerala", "India", 11.2588, 75.7804),
    "Chennai": ("Tamil Nadu", "India", 13.0827, 80.2707),
    "Coimbatore": ("Tamil Nadu", "India", 11.0168, 76.9558),
    "Madurai": ("Tamil Nadu", "India", 9.9252, 78.1198),
    "Los Angeles": ("California", "United States", 34.0522, -118.2437),
    "San Francisco": ("California", "United States", 37.7749, -122.4194),
    "San Diego": ("California", "United States", 32.7157, -117.1611),
    "Houston": ("Texas", "United States", 29.7604, -95.3698),
    "Dallas": ("Texas", "United States", 32.7767, -96.7970),
    "Austin": ("Texas", "United States", 30.2672, -97.7431),
    "New York City": ("New York", "United States", 40.7128, -74.0060),
    "Buffalo": ("New York", "United States", 42.8864, -78.8784),
    "Rochester": ("New York", "United States", 43.1566, -77.6088),
    "Toronto": ("Ontario", "Canada", 43.6532, -79.3832),
    "Ottawa": ("Ontario", "Canada", 45.4215, -75.6972),
    "Hamilton": ("Ontario", "Canada", 43.2557, -79.8711),
    "Montreal": ("Quebec", "Canada", 45.5017, -73.5673),
    "Quebec City": ("Quebec", "Canada", 46.8139, -71.2080),
    "Laval": ("Quebec", "Canada", 45.6066, -73.7124),
    "Sydney": ("New South Wales", "Australia", -33.8688, 151.2093),
    "Newcastle": ("New South Wales", "Australia", -32.9283, 151.7817),
    "Wollongong": ("New South Wales", "Australia", -34.4278, 150.8931),
    "Melbourne": ("Victoria", "Australia", -37.8136, 144.9631),
    "Geelong": ("Victoria", "Australia", -38.1499, 144.3617),
    "Ballarat": ("Victoria", "Australia", -37.5622, 143.8503),
    "London": ("England", "United Kingdom", 51.5074, -0.1278),
    "Manchester": ("England", "United Kingdom", 53.4808, -2.2426),
    "Liverpool": ("England", "United Kingdom", 53.4084, -2.9916),
    "Edinburgh": ("Scotland", "United Kingdom", 55.9533, -3.1883),
    "Glasgow": ("Scotland", "United Kingdom", 55.8642, -4.2518),
    "Aberdeen": ("Scotland", "United Kingdom", 57.1497, -2.0943),
}

ALL_MODES = [
    "Aeroplane", "Train", "Bus", "Car", "Two Wheeler", "Auto"
]

# (stay price level, food price level) compared with India
PRICE_LEVEL = {
    "India": (1.0, 1.0),
    "United States": (3.5, 4.5),
    "Canada": (3.2, 4.2),
    "Australia": (3.2, 4.2),
    "United Kingdom": (3.5, 4.5),
}

NORTH_AMERICA = ("United States", "Canada")


# ---------------------------------------------------------
# DISTANCE
# ---------------------------------------------------------

def distance_km(origin, destination):

    if origin not in CITIES or destination not in CITIES:
        return None

    lat1, lon1 = math.radians(CITIES[origin][2]), math.radians(CITIES[origin][3])
    lat2, lon2 = math.radians(CITIES[destination][2]), math.radians(CITIES[destination][3])

    a = (
        math.sin((lat2 - lat1) / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin((lon2 - lon1) / 2) ** 2
    )

    return 6371 * 2 * math.asin(math.sqrt(a))


# ---------------------------------------------------------
# WHICH VEHICLES MAKE SENSE
# ---------------------------------------------------------

def allowed_transport(origin, destination):
    """Only the sensible vehicles for this pair of cities."""

    if origin not in CITIES or destination not in CITIES:
        return list(ALL_MODES)

    if origin == destination:
        return []

    o_state, o_country = CITIES[origin][0], CITIES[origin][1]
    d_state, d_country = CITIES[destination][0], CITIES[destination][1]

    km = distance_km(origin, destination)

    # ---- different countries ----
    if o_country != d_country:

        modes = []

        if km >= 250:
            modes.append("Aeroplane")

        # land border trips between the USA and Canada
        if (
            o_country in NORTH_AMERICA
            and d_country in NORTH_AMERICA
            and km <= 800
        ):
            modes += ["Train", "Bus", "Car"]

        return modes or ["Aeroplane"]

    # ---- same country ----
    same_state = (o_state == d_state)
    india = (o_country == "India")

    limits = {
        "Bus": 1500 if india else 1000,
        "Train": 3000 if india else 1500,
        "Car": 1500 if india else 1000,
    }

    modes = []

    if km >= 250:
        modes.append("Aeroplane")

    if km <= limits["Train"]:
        modes.append("Train")

    if km <= limits["Bus"]:
        modes.append("Bus")

    if km <= limits["Car"]:
        modes.append("Car")

    if same_state and km <= (500 if india else 300):
        modes.append("Two Wheeler")

    if india and same_state and km <= 150:
        modes.append("Auto")

    return modes or ["Aeroplane"]


# ---------------------------------------------------------
# TRAVEL COST
# ---------------------------------------------------------

_RATE_PER_KM = {
    "India": {"Bus": 1.6, "Train": 1.8, "Car": 9.0,
              "Two Wheeler": 3.0, "Auto": 14.0},
    "Abroad": {"Bus": 5.0, "Train": 8.0, "Car": 14.0,
               "Two Wheeler": 6.0, "Auto": 14.0},
}

_MINIMUM = {
    "India": {"Bus": 100, "Train": 120, "Car": 800,
              "Two Wheeler": 150, "Auto": 200},
    "Abroad": {"Bus": 800, "Train": 1500, "Car": 3000,
               "Two Wheeler": 800, "Auto": 800},
}

# seats per vehicle for the vehicles that are hired per vehicle
_SEATS = {"Car": 4, "Two Wheeler": 2, "Auto": 3}


def _round10(value):
    return float(int(round(value / 10.0)) * 10)


def transport_cost(origin, destination, mode, travellers, round_trip=False):
    """Total travel cost for everybody (INR)."""

    km = distance_km(origin, destination)

    if km is None or mode not in ALL_MODES:
        return 0.0

    travellers = max(int(travellers), 1)

    o_country = CITIES[origin][1]
    d_country = CITIES[destination][1]
    india = (o_country == "India" and d_country == "India")
    region = "India" if india else "Abroad"

    if mode == "Aeroplane":

        if o_country != d_country:
            fare = 9000 + 5.2 * km
        elif india:
            fare = 2200 + 4.8 * km
        else:
            fare = 4500 + 6.5 * km

        total = fare * travellers

    else:

        if mode == "Train":
            road_km = km * 1.25
        else:
            road_km = km * 1.3

        price = max(
            road_km * _RATE_PER_KM[region][mode],
            _MINIMUM[region][mode]
        )

        if mode in _SEATS:
            vehicles = math.ceil(travellers / _SEATS[mode])
            total = price * vehicles
        else:
            total = price * travellers

    if round_trip:
        total *= 2

    return _round10(total)


# ---------------------------------------------------------
# STAY / FOOD PRICE LEVEL OF THE DESTINATION COUNTRY
# ---------------------------------------------------------

def stay_level(city):

    if city not in CITIES:
        return 1.0

    return PRICE_LEVEL.get(CITIES[city][1], (1.0, 1.0))[0]


def food_level(city):

    if city not in CITIES:
        return 1.0

    return PRICE_LEVEL.get(CITIES[city][1], (1.0, 1.0))[1]


def level_price(base, level):
    """Base INR price scaled by the country level, rounded to Rs.10."""

    return _round10(base * level)
