#!/usr/bin/env python3
"""Clima actual vía Open-Meteo (sin API key).

Uso:
  clima.py                 -> ciudad actual (geolocalización por IP)
  clima.py "Cuernavaca"    -> la ciudad indicada (geocodificación Open-Meteo)
"""
import json
import sys
import urllib.parse
import urllib.request

# Respaldo si no se puede detectar la ciudad actual.
RESPALDO = (18.8828, -99.1778, "Jiutepec, Morelos")


def get_json(url):
    with urllib.request.urlopen(url, timeout=15) as r:
        return json.load(r)


def ciudad_actual():
    """Ubicación aproximada por IP pública. Devuelve (lat, lon, nombre) o None."""
    try:
        d = get_json("https://ipwho.is/")
        if d.get("success"):
            nombre = ", ".join(p for p in (d.get("city"), d.get("region")) if p)
            return float(d["latitude"]), float(d["longitude"]), nombre
    except Exception:
        pass
    return None


def buscar_ciudad(texto):
    q = urllib.parse.quote(texto)
    d = get_json(
        "https://geocoding-api.open-meteo.com/v1/search"
        f"?name={q}&count=1&language=es&format=json"
    )
    res = d.get("results")
    if not res:
        sys.exit(f"No encontré la ciudad '{texto}'.")
    r = res[0]
    nombre = ", ".join(p for p in (r.get("name"), r.get("admin1"), r.get("country")) if p)
    return r["latitude"], r["longitude"], nombre


aviso = ""
if len(sys.argv) > 1:
    lat, lon, nombre = buscar_ciudad(" ".join(sys.argv[1:]))
else:
    ubic = ciudad_actual()
    if ubic:
        lat, lon, nombre = ubic
    else:
        lat, lon, nombre = RESPALDO
        aviso = " [no pude detectar tu ubicación; uso la ciudad de respaldo]"

c = get_json(
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={lat}&longitude={lon}"
    "&current=temperature_2m,apparent_temperature,relative_humidity_2m,"
    "precipitation,weather_code,wind_speed_10m"
    "&timezone=auto"
)["current"]

CODIGOS = {
    0: "despejado", 1: "mayormente despejado", 2: "parcialmente nublado",
    3: "nublado", 45: "niebla", 48: "niebla con escarcha",
    51: "llovizna ligera", 53: "llovizna", 55: "llovizna intensa",
    61: "lluvia ligera", 63: "lluvia", 65: "lluvia fuerte",
    80: "chubascos ligeros", 81: "chubascos", 82: "chubascos fuertes",
    95: "tormenta", 96: "tormenta con granizo", 99: "tormenta con granizo fuerte",
}
print(
    f"{nombre} ({c['time'].replace('T', ' ')} hora local): "
    f"{c['temperature_2m']}°C (sensación {c['apparent_temperature']}°C), "
    f"{CODIGOS.get(c['weather_code'], 'código ' + str(c['weather_code']))}, "
    f"humedad {c['relative_humidity_2m']}%, "
    f"viento {c['wind_speed_10m']} km/h, precipitación {c['precipitation']} mm"
    f"{aviso}"
)
