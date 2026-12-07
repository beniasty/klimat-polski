"""Download 1951–2025 daily data for all cities covered by the website (cached).

Run:  uv run python scripts/fetch_all_cities.py           # base variables -> data/raw/
      uv run python scripts/fetch_all_cities.py --extra   # ET0 + sunshine -> data/raw/extra/
      uv run python scripts/fetch_all_cities.py --air     # air quality 2013–2025 -> data/raw/air/
Long requests count as many API calls on Open-Meteo's free tier, so this may
pause on rate limits; it is safe to stop and re-run (finished cities are cached).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pogoda  # noqa: E402

if __name__ == "__main__":
    if "--air" in sys.argv:
        for city in pogoda.ALL_CITIES:
            pogoda.fetch_air(city)
            print(f"{city:20s} ok", flush=True)
    elif "--extra" in sys.argv:
        for city in pogoda.ALL_CITIES:
            cached = pogoda.extra_path(city).exists()
            pogoda.fetch_extra(city)
            print(f"{city:20s} {'(z cache)' if cached else '(pobrano)'}", flush=True)
    else:
        pogoda.fetch_all(cities=pogoda.ALL_CITIES)
