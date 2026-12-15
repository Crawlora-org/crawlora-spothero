import os

from crawlora_spothero import SpotHeroClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SpotHeroClient(api_key=api_key) as client:
    airports = client.airports()
    print('airports', airports)
    airport = client.airport(iata='ORD')
    print('airport', airport)
