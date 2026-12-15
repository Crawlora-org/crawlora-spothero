# crawlora-spothero — SpotHero API client for Python

Python client for Crawlora's hosted SpotHero API. It exposes 27 API endpoints covering parking facilities, airport listings, event parking, and hourly and monthly searches. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-homepage); the package does not run a browser or scrape
SpotHero locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
SpotHero or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-pricing)

## Install

```sh
python -m pip install crawlora-spothero
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_spothero import SpotHeroClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SpotHeroClient(api_key=api_key) as client:
    result_1 = client.airports()
    print(result_1)
    result_2 = client.airport(iata='ORD')
    print(result_2)
```

The package also exports `Client` as an alias for `SpotHeroClient`. Operation
methods are available directly in snake_case and through the `spothero`
group. The async package client is `AsyncSpotHeroClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-spothero/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_spothero import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.airports()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-spothero/blob/main/examples/python.py) for a complete usage example.

## Supported SpotHero API endpoints

This package exposes every route below through direct snake_case methods and the `spothero` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/spothero/airport-search` | `spothero-airport-search` | Search SpotHero airport parking with prices |
| `GET` | `/spothero/airports` | `spothero-airports` | List SpotHero airports |
| `GET` | `/spothero/airports/{iata}` | `spothero-airport` | SpotHero airport detail |
| `GET` | `/spothero/cities` | `spothero-cities` | List SpotHero cities |
| `GET` | `/spothero/cities/{id}` | `spothero-city` | SpotHero city detail and destination categories |
| `GET` | `/spothero/city-destination` | `spothero-city-destination` | SpotHero destination by URL slugs |
| `GET` | `/spothero/destination-categories` | `spothero-destination-categories` | List SpotHero destination categories |
| `GET` | `/spothero/destinations` | `spothero-destinations` | List SpotHero destinations |
| `GET` | `/spothero/destinations/{id}` | `spothero-destination` | SpotHero destination detail |
| `GET` | `/spothero/destinations/{id}/rates` | `spothero-destination-rates` | SpotHero destination average parking prices |
| `GET` | `/spothero/events` | `spothero-events` | List SpotHero events |
| `GET` | `/spothero/events/nearby` | `spothero-events-nearby` | List upcoming SpotHero events near a point |
| `GET` | `/spothero/events/search` | `spothero-events-search` | Search SpotHero events |
| `GET` | `/spothero/events/{id}` | `spothero-event` | SpotHero event detail |
| `GET` | `/spothero/events/{id}/details` | `spothero-event-details` | SpotHero event types and popularity |
| `GET` | `/spothero/facilities/lookup` | `spothero-facilities-lookup` | Look up many SpotHero facilities by id |
| `GET` | `/spothero/facilities/{id}` | `spothero-facility` | SpotHero facility detail |
| `GET` | `/spothero/facilities/{id}/details` | `spothero-facility-details` | SpotHero facility policies and redemption instructions |
| `GET` | `/spothero/facilities/{id}/monthly` | `spothero-facility-monthly` | SpotHero facility monthly availability and prices |
| `GET` | `/spothero/facilities/{id}/reviews` | `spothero-facility-reviews` | SpotHero facility customer reviews |
| `GET` | `/spothero/facilities/{id}/transient` | `spothero-facility-transient` | SpotHero facility hourly/daily availability and price |
| `GET` | `/spothero/monthly-search` | `spothero-monthly-search` | Search SpotHero monthly parking with prices |
| `GET` | `/spothero/performers` | `spothero-performers` | List SpotHero performers |
| `GET` | `/spothero/performers/search` | `spothero-performers-search` | Search SpotHero performers |
| `GET` | `/spothero/performers/{id}` | `spothero-performer` | SpotHero performer by id |
| `GET` | `/spothero/search-params` | `spothero-search-params` | Resolve a SpotHero search |
| `GET` | `/spothero/transient-search` | `spothero-transient-search` | Search SpotHero hourly/daily parking with prices |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
