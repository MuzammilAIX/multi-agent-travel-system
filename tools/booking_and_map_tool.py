import os
import re
import uuid
import requests
from dotenv import load_dotenv

load_dotenv()

AVIATIONSTACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")

AIRPORT_COORDS = {
    "ISB": (33.5490, 72.8257),
    "LHE": (31.5216, 74.4036),
    "KHI": (24.9065, 67.1609),
    "DXB": (25.2532, 55.3657),
    "DOH": (25.2731, 51.6081),
    "AUH": (24.4330, 54.6511),
    "NRT": (35.7720, 140.3929),
    "HND": (35.5494, 139.7798),
    "DEL": (28.5562, 77.1000),
    "LHR": (51.4700, -0.4543),
}

CATALOG = {
    "flight": [
        {"id": "FLT-101", "title": "Economy Saver (1-Stop)", "price": 360.0, "style": "budget", "details": "Checked bag included, lowest fare"},
        {"id": "FLT-102", "title": "Direct / Fast Economy", "price": 540.0, "style": "comfort", "details": "Shorter travel time, flexible change"},
    ],
    "hotel": [
        {"id": "HTL-201", "title": "Central Budget Hotel / Guesthouse", "price": 48.0, "style": "budget", "details": "Per night, Wi-Fi, central transit access"},
        {"id": "HTL-202", "title": "4-Star City Comfort Hotel", "price": 115.0, "style": "comfort", "details": "Per night, breakfast & lounge access"},
    ],
    "extras": [
        {"id": "EXT-301", "title": "Airport Transfer + 7-Day Travel eSIM", "price": 30.0, "style": "budget", "details": "Low-cost arrival pickup + data"},
        {"id": "EXT-302", "title": "Private Chauffeur + Full Travel Insurance", "price": 90.0, "style": "comfort", "details": "Door-to-door transfer + broad coverage"},
    ],
}


def extract_flight_code(query: str) -> str | None:
    match = re.search(r"\b([A-Z]{2,3}\s?\d{1,4})\b", query.upper())
    return match.group(1).replace(" ", "") if match else None


def get_flight_status_map(query: str, flight_code: str = "", origin: str = "ISB", destination: str = "DXB") -> dict:
    code = (flight_code or extract_flight_code(query) or "PK701").upper()
    orig = origin.upper().strip() or "ISB"
    dest = destination.upper().strip() or "DXB"

    status_text = "Scheduled / En Route (Simulated Preview)"
    airline_name = "Partner Airline"
    dep_airport = orig
    arr_airport = dest

    if AVIATIONSTACK_API_KEY:
        try:
            resp = requests.get(
                "http://api.aviationstack.com/v1/flights",
                params={"access_key": AVIATIONSTACK_API_KEY, "flight_iata": code, "limit": 1},
                timeout=8,
            )
            payload = resp.json()
            rows = payload.get("data") or []
            if rows:
                row = rows[0]
                airline_name = (row.get("airline") or {}).get("name") or airline_name
                dep_airport = (row.get("departure") or {}).get("airport") or dep_airport
                arr_airport = (row.get("arrival") or {}).get("airport") or arr_airport
                status_text = row.get("flight_status") or status_text
                dep_iata = ((row.get("departure") or {}).get("iata") or orig).upper()
                arr_iata = ((row.get("arrival") or {}).get("iata") or dest).upper()
                if dep_iata in AIRPORT_COORDS:
                    orig = dep_iata
                if arr_iata in AIRPORT_COORDS:
                    dest = arr_iata
        except Exception:
            pass

    o_lat, o_lon = AIRPORT_COORDS.get(orig, (33.5490, 72.8257))
    d_lat, d_lon = AIRPORT_COORDS.get(dest, (25.2532, 55.3657))
    m_lat = (o_lat + d_lat) / 2
    m_lon = (o_lon + d_lon) / 2

    return {
        "flight_code": code,
        "airline": airline_name,
        "route": f"{orig} -> {dest}",
        "departure": dep_airport,
        "arrival": arr_airport,
        "status": status_text,
        "map_df": [
            {"name": f"Origin: {orig}", "lat": o_lat, "lon": o_lon},
            {"name": f"Flight {code}", "lat": m_lat, "lon": m_lon},
            {"name": f"Destination: {dest}", "lat": d_lat, "lon": d_lon},
        ],
    }


def search_low_price_options(category: str, max_price: float | None = None, preference: str = "budget") -> list[dict]:
    options = list(CATALOG.get(category, []))
    if max_price is not None and max_price > 0:
        filtered = [opt for opt in options if opt["price"] <= max_price]
        if filtered:
            options = filtered
    return sorted(options, key=lambda x: (0 if x["style"] == preference else 1, x["price"]))


def execute_booking(category: str, option: dict, traveler_name: str, preferences: dict) -> dict:
    return {
        "booking_ref": f"TRV-{uuid.uuid4().hex[:6].upper()}",
        "category": category,
        "item": option["title"],
        "price_usd": option["price"],
        "traveler": traveler_name or "Guest",
        "preferences": preferences,
        "status": "CONFIRMED",
    }