"""Typed SpotHero client for the Crawlora hosted API."""

from .platform import SpotHeroClient, AsyncSpotHeroClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SpotHeroClient
AsyncClient = AsyncSpotHeroClient
__version__ = '0.1.0'
DISPLAY_NAME = 'SpotHero'
PLATFORM = 'spothero'
CONTRACT_REVISION = 'sha256:34c906dec2a78e170af9f132a8eabe37443bbc0a3e716af3c116aaaf042e4e6e'

__all__ = [
    "SpotHeroClient", "AsyncSpotHeroClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
