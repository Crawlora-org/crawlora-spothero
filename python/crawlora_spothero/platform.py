"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SpotHeroClient(CrawloraClient):
    """Synchronous SpotHero API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-spothero-python/0.1.0')
        super().__init__(*args, **kwargs)

    def airport_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-airport-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def airports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-airports', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-airport', params, response_type=response_type, timeout=timeout, headers=headers)

    def cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    def city(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-city', params, response_type=response_type, timeout=timeout, headers=headers)

    def city_destination(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-city-destination', params, response_type=response_type, timeout=timeout, headers=headers)

    def destination_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-destination-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def destinations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-destinations', params, response_type=response_type, timeout=timeout, headers=headers)

    def destination(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-destination', params, response_type=response_type, timeout=timeout, headers=headers)

    def destination_rates(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-destination-rates', params, response_type=response_type, timeout=timeout, headers=headers)

    def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def events_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-events-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def events_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-events-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-event-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def facilities_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-facilities-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def facility(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-facility', params, response_type=response_type, timeout=timeout, headers=headers)

    def facility_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-facility-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def facility_monthly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-facility-monthly', params, response_type=response_type, timeout=timeout, headers=headers)

    def facility_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-facility-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def facility_transient(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-facility-transient', params, response_type=response_type, timeout=timeout, headers=headers)

    def monthly_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-monthly-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def performers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-performers', params, response_type=response_type, timeout=timeout, headers=headers)

    def performers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-performers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def performer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-performer', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_params(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-search-params', params, response_type=response_type, timeout=timeout, headers=headers)

    def transient_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('spothero-transient-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSpotHeroClient(AsyncCrawloraClient):
    """Asynchronous SpotHero API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-spothero-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def airport_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-airport-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-airports', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-airport', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def city(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-city', params, response_type=response_type, timeout=timeout, headers=headers)

    async def city_destination(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-city-destination', params, response_type=response_type, timeout=timeout, headers=headers)

    async def destination_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-destination-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def destinations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-destinations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def destination(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-destination', params, response_type=response_type, timeout=timeout, headers=headers)

    async def destination_rates(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-destination-rates', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-events-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-events-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-event-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facilities_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-facilities-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facility(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-facility', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facility_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-facility-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facility_monthly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-facility-monthly', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facility_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-facility-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facility_transient(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-facility-transient', params, response_type=response_type, timeout=timeout, headers=headers)

    async def monthly_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-monthly-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def performers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-performers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def performers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-performers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def performer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-performer', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_params(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-search-params', params, response_type=response_type, timeout=timeout, headers=headers)

    async def transient_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('spothero-transient-search', params, response_type=response_type, timeout=timeout, headers=headers)
