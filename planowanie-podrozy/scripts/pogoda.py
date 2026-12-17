#!/usr/bin/env python3
"""Klimat miesięczny dla miejsca: średnie temperatury i opady z Open-Meteo (bez klucza).
Użycie: narzedzia/pogoda.py "Lizbona" 2026-05   (miesiąc z ubiegłego roku jako przybliżenie klimatu)"""
import json, sys, urllib.parse, urllib.request

def get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.load(r)

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    miejsce, rm = sys.argv[1], sys.argv[2]
    geo = get("https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode({"name": miejsce, "count": 1, "language": "pl"}))
    if not geo.get("results"):
        sys.exit(f"Nie znaleziono: {miejsce}")
    g = geo["results"][0]
    rok, mies = map(int, rm.split("-"))
    start, end = f"{rok}-{mies:02d}-01", f"{rok}-{mies:02d}-28"
    d = get("https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode({
        "latitude": g["latitude"], "longitude": g["longitude"], "start_date": start, "end_date": end,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum", "timezone": "auto"}))["daily"]
    n = len(d["time"])
    tmax = sum(d["temperature_2m_max"]) / n
    tmin = sum(d["temperature_2m_min"]) / n
    dni_deszcz = sum(1 for p in d["precipitation_sum"] if p and p >= 1.0)
    print(f"{g['name']}, {g.get('country','')} ({g['latitude']:.2f}, {g['longitude']:.2f}) — {rm}")
    print(f"śr. max {tmax:.0f} °C, śr. min {tmin:.0f} °C, dni z deszczem ≥ 1 mm: {dni_deszcz}/{n}")

if __name__ == "__main__":
    main()
