from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSpotheroTransientSearchResponse = TypedDict('ModelSpotheroTransientSearchResponse', {
    '@next': NotRequired[str],
    'display': NotRequired[dict[str, Any]],
    'results': NotRequired[list[ModelSpotheroTransientListing]],
    'tracking': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroTransientListing = TypedDict('ModelSpotheroTransientListing', {
    'availability': NotRequired[ModelSpotheroAvailability],
    'distance': NotRequired[ModelSpotheroDistance],
    'facility': NotRequired[ModelSpotheroFacility],
    'options': NotRequired[dict[str, Any]],
    'rates': NotRequired[list[dict[str, Any]]],
    'vehicle': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroFacility = TypedDict('ModelSpotheroFacility', {
    'common': NotRequired[ModelSpotheroFacilityCommon],
}, total=False)

ModelSpotheroFacilityCommon = TypedDict('ModelSpotheroFacilityCommon', {
    'addresses': NotRequired[list[ModelSpotheroAddress]],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'rating': NotRequired[ModelSpotheroRating],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSpotheroRating = TypedDict('ModelSpotheroRating', {
    'average': NotRequired[float],
    'count': NotRequired[int],
}, total=False)

ModelSpotheroAddress = TypedDict('ModelSpotheroAddress', {
    'city': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'street_address': NotRequired[str],
}, total=False)

ModelSpotheroDistance = TypedDict('ModelSpotheroDistance', {
    'walking_meters': NotRequired[int],
}, total=False)

ModelSpotheroAvailability = TypedDict('ModelSpotheroAvailability', {
    'available': NotRequired[bool],
    'available_spaces': NotRequired[int],
}, total=False)

ModelSpotheroSearchParamsResponse = TypedDict('ModelSpotheroSearchParamsResponse', {
    'params': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroPerformerResponse = TypedDict('ModelSpotheroPerformerResponse', {
    'performer': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroPerformersSearchResponse = TypedDict('ModelSpotheroPerformersSearchResponse', {
    'performers': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelSpotheroPerformersResponse = TypedDict('ModelSpotheroPerformersResponse', {
    'count': NotRequired[int],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'performers': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelSpotheroFacilityRatesResponse = TypedDict('ModelSpotheroFacilityRatesResponse', {
    'result': NotRequired[dict[str, Any]],
    'tracking': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroFacilityReviewsResponse = TypedDict('ModelSpotheroFacilityReviewsResponse', {
    'count': NotRequired[int],
    'facility_id': NotRequired[int],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'reviews': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelSpotheroFacilityDetailsResponse = TypedDict('ModelSpotheroFacilityDetailsResponse', {
    'details': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroFacilityResponse = TypedDict('ModelSpotheroFacilityResponse', {
    'facility': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroFacilitiesLookupResponse = TypedDict('ModelSpotheroFacilitiesLookupResponse', {
    'count': NotRequired[int],
    'facilities': NotRequired[list[dict[str, Any]]],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ModelSpotheroEventDetailsResponse = TypedDict('ModelSpotheroEventDetailsResponse', {
    'event': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroEventResponse = TypedDict('ModelSpotheroEventResponse', {
    'event': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroEventsSearchResponse = TypedDict('ModelSpotheroEventsSearchResponse', {
    'events': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelSpotheroEventsNearbyResponse = TypedDict('ModelSpotheroEventsNearbyResponse', {
    'events': NotRequired[list[dict[str, Any]]],
    'resolved_location': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroEventsResponse = TypedDict('ModelSpotheroEventsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[dict[str, Any]]],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ModelSpotheroDestinationRatesResponse = TypedDict('ModelSpotheroDestinationRatesResponse', {
    'rates': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroDestinationResponse = TypedDict('ModelSpotheroDestinationResponse', {
    'destination': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroDestinationsResponse = TypedDict('ModelSpotheroDestinationsResponse', {
    'count': NotRequired[int],
    'destinations': NotRequired[list[dict[str, Any]]],
    'has_next': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ModelSpotheroDestinationCategoriesResponse = TypedDict('ModelSpotheroDestinationCategoriesResponse', {
    'categories': NotRequired[list[ModelSpotheroDestinationCategory]],
    'count': NotRequired[int],
}, total=False)

ModelSpotheroDestinationCategory = TypedDict('ModelSpotheroDestinationCategory', {
    'id': NotRequired[int],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSpotheroCityResponse = TypedDict('ModelSpotheroCityResponse', {
    'city': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroCitiesResponse = TypedDict('ModelSpotheroCitiesResponse', {
    'cities': NotRequired[list[dict[str, Any]]],
    'count': NotRequired[int],
}, total=False)

ModelSpotheroAirportResponse = TypedDict('ModelSpotheroAirportResponse', {
    'airport': NotRequired[dict[str, Any]],
}, total=False)

ModelSpotheroAirportsResponse = TypedDict('ModelSpotheroAirportsResponse', {
    'airports': NotRequired[list[dict[str, Any]]],
    'count': NotRequired[int],
}, total=False)

ModelSpotheroAirportSearchResponse = TypedDict('ModelSpotheroAirportSearchResponse', {
    '@next': NotRequired[str],
    'airport': NotRequired[dict[str, Any]],
    'display': NotRequired[dict[str, Any]],
    'results': NotRequired[list[dict[str, Any]]],
    'tracking': NotRequired[dict[str, Any]],
}, total=False)

SpotheroAirportSearchResponse = ModelSpotheroAirportSearchResponse
SpotheroAirportSearchParams = TypedDict('SpotheroAirportSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'iata': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
    'page_size': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

SpotheroAirportsResponse = ModelSpotheroAirportsResponse
SpotheroAirportsParams = TypedDict('SpotheroAirportsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SpotheroAirportResponse = ModelSpotheroAirportResponse
SpotheroAirportParams = TypedDict('SpotheroAirportParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'iata': Required[str],
}, total=False)

SpotheroCitiesResponse = ModelSpotheroCitiesResponse
SpotheroCitiesParams = TypedDict('SpotheroCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
}, total=False)

SpotheroCityResponse = ModelSpotheroCityResponse
SpotheroCityParams = TypedDict('SpotheroCityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroCityDestinationResponse = ModelSpotheroDestinationResponse
SpotheroCityDestinationParams = TypedDict('SpotheroCityDestinationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city': Required[str],
    'slug': Required[str],
}, total=False)

SpotheroDestinationCategoriesResponse = ModelSpotheroDestinationCategoriesResponse
SpotheroDestinationCategoriesParams = TypedDict('SpotheroDestinationCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SpotheroDestinationsResponse = ModelSpotheroDestinationsResponse
SpotheroDestinationsParams = TypedDict('SpotheroDestinationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[int],
    'category': NotRequired[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '47', '48', '49', '82', '83', '84', '117', '150', 'neighborhood', 'theaters-and-venues', 'landmark', 'airport', 'hotel', 'restaurant', 'points-of-interest', 'university-parking', 'stadium', 'festival', 'office-buildings', 'boroughs', 'businesses', 'fitness', 'condo-buildings', 'intersections', 'parking-spots', 'addresses', 'zip-codes', 'travel', 'cities', 'Cruise']],
    'title': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroDestinationResponse = ModelSpotheroDestinationResponse
SpotheroDestinationParams = TypedDict('SpotheroDestinationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroDestinationRatesResponse = ModelSpotheroDestinationRatesResponse
SpotheroDestinationRatesParams = TypedDict('SpotheroDestinationRatesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroEventsResponse = ModelSpotheroEventsResponse
SpotheroEventsParams = TypedDict('SpotheroEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'destination_id': NotRequired[int],
    'city': NotRequired[str],
    'ordering': NotRequired[Literal['starts', '-starts', 'ends', '-ends', 'title', '-title']],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroEventsNearbyResponse = ModelSpotheroEventsNearbyResponse
SpotheroEventsNearbyParams = TypedDict('SpotheroEventsNearbyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[str],
    'lon': Required[str],
    'country': NotRequired[Literal['us', 'ca']],
    'limit': NotRequired[int],
}, total=False)

SpotheroEventsSearchResponse = ModelSpotheroEventsSearchResponse
SpotheroEventsSearchParams = TypedDict('SpotheroEventsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'limit': NotRequired[int],
    'ends': NotRequired[str],
}, total=False)

SpotheroEventResponse = ModelSpotheroEventResponse
SpotheroEventParams = TypedDict('SpotheroEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroEventDetailsResponse = ModelSpotheroEventDetailsResponse
SpotheroEventDetailsParams = TypedDict('SpotheroEventDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroFacilitiesLookupResponse = ModelSpotheroFacilitiesLookupResponse
SpotheroFacilitiesLookupParams = TypedDict('SpotheroFacilitiesLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroFacilityResponse = ModelSpotheroFacilityResponse
SpotheroFacilityParams = TypedDict('SpotheroFacilityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroFacilityDetailsResponse = ModelSpotheroFacilityDetailsResponse
SpotheroFacilityDetailsParams = TypedDict('SpotheroFacilityDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroFacilityMonthlyResponse = ModelSpotheroFacilityRatesResponse
SpotheroFacilityMonthlyParams = TypedDict('SpotheroFacilityMonthlyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'starts': NotRequired[str],
}, total=False)

SpotheroFacilityReviewsResponse = ModelSpotheroFacilityReviewsResponse
SpotheroFacilityReviewsParams = TypedDict('SpotheroFacilityReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'page': NotRequired[int],
}, total=False)

SpotheroFacilityTransientResponse = ModelSpotheroFacilityRatesResponse
SpotheroFacilityTransientParams = TypedDict('SpotheroFacilityTransientParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
}, total=False)

SpotheroMonthlySearchResponse = ModelSpotheroTransientSearchResponse
SpotheroMonthlySearchParams = TypedDict('SpotheroMonthlySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'sort_by': NotRequired[Literal['relevance']],
    'after': NotRequired[str],
}, total=False)

SpotheroPerformersResponse = ModelSpotheroPerformersResponse
SpotheroPerformersParams = TypedDict('SpotheroPerformersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroPerformersSearchResponse = ModelSpotheroPerformersSearchResponse
SpotheroPerformersSearchParams = TypedDict('SpotheroPerformersSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

SpotheroPerformerResponse = ModelSpotheroPerformerResponse
SpotheroPerformerParams = TypedDict('SpotheroPerformerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SpotheroSearchParamsResponse = ModelSpotheroSearchParamsResponse
SpotheroSearchParamsParams = TypedDict('SpotheroSearchParamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'monthly': NotRequired[bool],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
}, total=False)

SpotheroTransientSearchResponse = ModelSpotheroTransientSearchResponse
SpotheroTransientSearchParams = TypedDict('SpotheroTransientSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'after': NotRequired[str],
    'overflow_candidates': NotRequired[str],
}, total=False)

class SpotheroGroup:
    @overload
    def airport_search(self, **params: Unpack[SpotheroAirportSearchStreamParams]) -> BinaryIO: ...
    @overload
    def airport_search(self, **params: Unpack[SpotheroAirportSearchTextResponseParams]) -> str: ...
    @overload
    def airport_search(self, **params: Unpack[SpotheroAirportSearchDefaultParams]) -> SpotheroAirportSearchResponse: ...
    @overload
    def airports(self, **params: Unpack[SpotheroAirportsStreamParams]) -> BinaryIO: ...
    @overload
    def airports(self, **params: Unpack[SpotheroAirportsTextResponseParams]) -> str: ...
    @overload
    def airports(self, **params: Unpack[SpotheroAirportsDefaultParams]) -> SpotheroAirportsResponse: ...
    @overload
    def airport(self, **params: Unpack[SpotheroAirportStreamParams]) -> BinaryIO: ...
    @overload
    def airport(self, **params: Unpack[SpotheroAirportTextResponseParams]) -> str: ...
    @overload
    def airport(self, **params: Unpack[SpotheroAirportDefaultParams]) -> SpotheroAirportResponse: ...
    @overload
    def cities(self, **params: Unpack[SpotheroCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[SpotheroCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[SpotheroCitiesDefaultParams]) -> SpotheroCitiesResponse: ...
    @overload
    def city(self, **params: Unpack[SpotheroCityStreamParams]) -> BinaryIO: ...
    @overload
    def city(self, **params: Unpack[SpotheroCityTextResponseParams]) -> str: ...
    @overload
    def city(self, **params: Unpack[SpotheroCityDefaultParams]) -> SpotheroCityResponse: ...
    @overload
    def city_destination(self, **params: Unpack[SpotheroCityDestinationStreamParams]) -> BinaryIO: ...
    @overload
    def city_destination(self, **params: Unpack[SpotheroCityDestinationTextResponseParams]) -> str: ...
    @overload
    def city_destination(self, **params: Unpack[SpotheroCityDestinationDefaultParams]) -> SpotheroCityDestinationResponse: ...
    @overload
    def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesTextResponseParams]) -> str: ...
    @overload
    def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesDefaultParams]) -> SpotheroDestinationCategoriesResponse: ...
    @overload
    def destinations(self, **params: Unpack[SpotheroDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def destinations(self, **params: Unpack[SpotheroDestinationsTextResponseParams]) -> str: ...
    @overload
    def destinations(self, **params: Unpack[SpotheroDestinationsDefaultParams]) -> SpotheroDestinationsResponse: ...
    @overload
    def destination(self, **params: Unpack[SpotheroDestinationStreamParams]) -> BinaryIO: ...
    @overload
    def destination(self, **params: Unpack[SpotheroDestinationTextResponseParams]) -> str: ...
    @overload
    def destination(self, **params: Unpack[SpotheroDestinationDefaultParams]) -> SpotheroDestinationResponse: ...
    @overload
    def destination_rates(self, **params: Unpack[SpotheroDestinationRatesStreamParams]) -> BinaryIO: ...
    @overload
    def destination_rates(self, **params: Unpack[SpotheroDestinationRatesTextResponseParams]) -> str: ...
    @overload
    def destination_rates(self, **params: Unpack[SpotheroDestinationRatesDefaultParams]) -> SpotheroDestinationRatesResponse: ...
    @overload
    def events(self, **params: Unpack[SpotheroEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[SpotheroEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[SpotheroEventsDefaultParams]) -> SpotheroEventsResponse: ...
    @overload
    def events_nearby(self, **params: Unpack[SpotheroEventsNearbyStreamParams]) -> BinaryIO: ...
    @overload
    def events_nearby(self, **params: Unpack[SpotheroEventsNearbyTextResponseParams]) -> str: ...
    @overload
    def events_nearby(self, **params: Unpack[SpotheroEventsNearbyDefaultParams]) -> SpotheroEventsNearbyResponse: ...
    @overload
    def events_search(self, **params: Unpack[SpotheroEventsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def events_search(self, **params: Unpack[SpotheroEventsSearchTextResponseParams]) -> str: ...
    @overload
    def events_search(self, **params: Unpack[SpotheroEventsSearchDefaultParams]) -> SpotheroEventsSearchResponse: ...
    @overload
    def event(self, **params: Unpack[SpotheroEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[SpotheroEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[SpotheroEventDefaultParams]) -> SpotheroEventResponse: ...
    @overload
    def event_details(self, **params: Unpack[SpotheroEventDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def event_details(self, **params: Unpack[SpotheroEventDetailsTextResponseParams]) -> str: ...
    @overload
    def event_details(self, **params: Unpack[SpotheroEventDetailsDefaultParams]) -> SpotheroEventDetailsResponse: ...
    @overload
    def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupStreamParams]) -> BinaryIO: ...
    @overload
    def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupTextResponseParams]) -> str: ...
    @overload
    def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupDefaultParams]) -> SpotheroFacilitiesLookupResponse: ...
    @overload
    def facility(self, **params: Unpack[SpotheroFacilityStreamParams]) -> BinaryIO: ...
    @overload
    def facility(self, **params: Unpack[SpotheroFacilityTextResponseParams]) -> str: ...
    @overload
    def facility(self, **params: Unpack[SpotheroFacilityDefaultParams]) -> SpotheroFacilityResponse: ...
    @overload
    def facility_details(self, **params: Unpack[SpotheroFacilityDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def facility_details(self, **params: Unpack[SpotheroFacilityDetailsTextResponseParams]) -> str: ...
    @overload
    def facility_details(self, **params: Unpack[SpotheroFacilityDetailsDefaultParams]) -> SpotheroFacilityDetailsResponse: ...
    @overload
    def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyStreamParams]) -> BinaryIO: ...
    @overload
    def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyTextResponseParams]) -> str: ...
    @overload
    def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyDefaultParams]) -> SpotheroFacilityMonthlyResponse: ...
    @overload
    def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsTextResponseParams]) -> str: ...
    @overload
    def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsDefaultParams]) -> SpotheroFacilityReviewsResponse: ...
    @overload
    def facility_transient(self, **params: Unpack[SpotheroFacilityTransientStreamParams]) -> BinaryIO: ...
    @overload
    def facility_transient(self, **params: Unpack[SpotheroFacilityTransientTextResponseParams]) -> str: ...
    @overload
    def facility_transient(self, **params: Unpack[SpotheroFacilityTransientDefaultParams]) -> SpotheroFacilityTransientResponse: ...
    @overload
    def monthly_search(self, **params: Unpack[SpotheroMonthlySearchStreamParams]) -> BinaryIO: ...
    @overload
    def monthly_search(self, **params: Unpack[SpotheroMonthlySearchTextResponseParams]) -> str: ...
    @overload
    def monthly_search(self, **params: Unpack[SpotheroMonthlySearchDefaultParams]) -> SpotheroMonthlySearchResponse: ...
    @overload
    def performers(self, **params: Unpack[SpotheroPerformersStreamParams]) -> BinaryIO: ...
    @overload
    def performers(self, **params: Unpack[SpotheroPerformersTextResponseParams]) -> str: ...
    @overload
    def performers(self, **params: Unpack[SpotheroPerformersDefaultParams]) -> SpotheroPerformersResponse: ...
    @overload
    def performers_search(self, **params: Unpack[SpotheroPerformersSearchStreamParams]) -> BinaryIO: ...
    @overload
    def performers_search(self, **params: Unpack[SpotheroPerformersSearchTextResponseParams]) -> str: ...
    @overload
    def performers_search(self, **params: Unpack[SpotheroPerformersSearchDefaultParams]) -> SpotheroPerformersSearchResponse: ...
    @overload
    def performer(self, **params: Unpack[SpotheroPerformerStreamParams]) -> BinaryIO: ...
    @overload
    def performer(self, **params: Unpack[SpotheroPerformerTextResponseParams]) -> str: ...
    @overload
    def performer(self, **params: Unpack[SpotheroPerformerDefaultParams]) -> SpotheroPerformerResponse: ...
    @overload
    def search_params(self, **params: Unpack[SpotheroSearchParamsStreamParams]) -> BinaryIO: ...
    @overload
    def search_params(self, **params: Unpack[SpotheroSearchParamsTextResponseParams]) -> str: ...
    @overload
    def search_params(self, **params: Unpack[SpotheroSearchParamsDefaultParams]) -> SpotheroSearchParamsResponse: ...
    @overload
    def transient_search(self, **params: Unpack[SpotheroTransientSearchStreamParams]) -> BinaryIO: ...
    @overload
    def transient_search(self, **params: Unpack[SpotheroTransientSearchTextResponseParams]) -> str: ...
    @overload
    def transient_search(self, **params: Unpack[SpotheroTransientSearchDefaultParams]) -> SpotheroTransientSearchResponse: ...

OperationId = Literal[
    'spothero-airport-search',
    'spothero-airports',
    'spothero-airport',
    'spothero-cities',
    'spothero-city',
    'spothero-city-destination',
    'spothero-destination-categories',
    'spothero-destinations',
    'spothero-destination',
    'spothero-destination-rates',
    'spothero-events',
    'spothero-events-nearby',
    'spothero-events-search',
    'spothero-event',
    'spothero-event-details',
    'spothero-facilities-lookup',
    'spothero-facility',
    'spothero-facility-details',
    'spothero-facility-monthly',
    'spothero-facility-reviews',
    'spothero-facility-transient',
    'spothero-monthly-search',
    'spothero-performers',
    'spothero-performers-search',
    'spothero-performer',
    'spothero-search-params',
    'spothero-transient-search',
]

class CrawloraClient:
    spothero: SpotheroGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-airport-search'],
        params: SpotheroAirportSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroAirportSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-airports'],
        params: SpotheroAirportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroAirportsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-airport'],
        params: SpotheroAirportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroAirportResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-cities'],
        params: SpotheroCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-city'],
        params: SpotheroCityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroCityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-city-destination'],
        params: SpotheroCityDestinationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroCityDestinationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-destination-categories'],
        params: SpotheroDestinationCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-destinations'],
        params: SpotheroDestinationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-destination'],
        params: SpotheroDestinationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-destination-rates'],
        params: SpotheroDestinationRatesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationRatesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-events'],
        params: SpotheroEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-events-nearby'],
        params: SpotheroEventsNearbyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventsNearbyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-events-search'],
        params: SpotheroEventsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-event'],
        params: SpotheroEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-event-details'],
        params: SpotheroEventDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-facilities-lookup'],
        params: SpotheroFacilitiesLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilitiesLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-facility'],
        params: SpotheroFacilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-facility-details'],
        params: SpotheroFacilityDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-facility-monthly'],
        params: SpotheroFacilityMonthlyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityMonthlyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-facility-reviews'],
        params: SpotheroFacilityReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-facility-transient'],
        params: SpotheroFacilityTransientParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityTransientResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-monthly-search'],
        params: SpotheroMonthlySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroMonthlySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-performers'],
        params: SpotheroPerformersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroPerformersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-performers-search'],
        params: SpotheroPerformersSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroPerformersSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-performer'],
        params: SpotheroPerformerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroPerformerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-search-params'],
        params: SpotheroSearchParamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroSearchParamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['spothero-transient-search'],
        params: SpotheroTransientSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroTransientSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-airport-search'],
        params: SpotheroAirportSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroAirportSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-airports'],
        params: SpotheroAirportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroAirportsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-airport'],
        params: SpotheroAirportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroAirportResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-cities'],
        params: SpotheroCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-city'],
        params: SpotheroCityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroCityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-city-destination'],
        params: SpotheroCityDestinationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroCityDestinationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-destination-categories'],
        params: SpotheroDestinationCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-destinations'],
        params: SpotheroDestinationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-destination'],
        params: SpotheroDestinationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-destination-rates'],
        params: SpotheroDestinationRatesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroDestinationRatesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-events'],
        params: SpotheroEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-events-nearby'],
        params: SpotheroEventsNearbyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventsNearbyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-events-search'],
        params: SpotheroEventsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-event'],
        params: SpotheroEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-event-details'],
        params: SpotheroEventDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroEventDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-facilities-lookup'],
        params: SpotheroFacilitiesLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilitiesLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-facility'],
        params: SpotheroFacilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-facility-details'],
        params: SpotheroFacilityDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-facility-monthly'],
        params: SpotheroFacilityMonthlyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityMonthlyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-facility-reviews'],
        params: SpotheroFacilityReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-facility-transient'],
        params: SpotheroFacilityTransientParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroFacilityTransientResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-monthly-search'],
        params: SpotheroMonthlySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroMonthlySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-performers'],
        params: SpotheroPerformersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroPerformersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-performers-search'],
        params: SpotheroPerformersSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroPerformersSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-performer'],
        params: SpotheroPerformerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroPerformerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-search-params'],
        params: SpotheroSearchParamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroSearchParamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['spothero-transient-search'],
        params: SpotheroTransientSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SpotheroTransientSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SpotHeroClient(CrawloraClient):
    def __enter__(self) -> SpotHeroClient: ...
    @overload
    def airport_search(self, **params: Unpack[SpotheroAirportSearchStreamParams]) -> BinaryIO: ...
    @overload
    def airport_search(self, **params: Unpack[SpotheroAirportSearchTextResponseParams]) -> str: ...
    @overload
    def airport_search(self, **params: Unpack[SpotheroAirportSearchDefaultParams]) -> SpotheroAirportSearchResponse: ...
    @overload
    def airports(self, **params: Unpack[SpotheroAirportsStreamParams]) -> BinaryIO: ...
    @overload
    def airports(self, **params: Unpack[SpotheroAirportsTextResponseParams]) -> str: ...
    @overload
    def airports(self, **params: Unpack[SpotheroAirportsDefaultParams]) -> SpotheroAirportsResponse: ...
    @overload
    def airport(self, **params: Unpack[SpotheroAirportStreamParams]) -> BinaryIO: ...
    @overload
    def airport(self, **params: Unpack[SpotheroAirportTextResponseParams]) -> str: ...
    @overload
    def airport(self, **params: Unpack[SpotheroAirportDefaultParams]) -> SpotheroAirportResponse: ...
    @overload
    def cities(self, **params: Unpack[SpotheroCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[SpotheroCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[SpotheroCitiesDefaultParams]) -> SpotheroCitiesResponse: ...
    @overload
    def city(self, **params: Unpack[SpotheroCityStreamParams]) -> BinaryIO: ...
    @overload
    def city(self, **params: Unpack[SpotheroCityTextResponseParams]) -> str: ...
    @overload
    def city(self, **params: Unpack[SpotheroCityDefaultParams]) -> SpotheroCityResponse: ...
    @overload
    def city_destination(self, **params: Unpack[SpotheroCityDestinationStreamParams]) -> BinaryIO: ...
    @overload
    def city_destination(self, **params: Unpack[SpotheroCityDestinationTextResponseParams]) -> str: ...
    @overload
    def city_destination(self, **params: Unpack[SpotheroCityDestinationDefaultParams]) -> SpotheroCityDestinationResponse: ...
    @overload
    def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesTextResponseParams]) -> str: ...
    @overload
    def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesDefaultParams]) -> SpotheroDestinationCategoriesResponse: ...
    @overload
    def destinations(self, **params: Unpack[SpotheroDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def destinations(self, **params: Unpack[SpotheroDestinationsTextResponseParams]) -> str: ...
    @overload
    def destinations(self, **params: Unpack[SpotheroDestinationsDefaultParams]) -> SpotheroDestinationsResponse: ...
    @overload
    def destination(self, **params: Unpack[SpotheroDestinationStreamParams]) -> BinaryIO: ...
    @overload
    def destination(self, **params: Unpack[SpotheroDestinationTextResponseParams]) -> str: ...
    @overload
    def destination(self, **params: Unpack[SpotheroDestinationDefaultParams]) -> SpotheroDestinationResponse: ...
    @overload
    def destination_rates(self, **params: Unpack[SpotheroDestinationRatesStreamParams]) -> BinaryIO: ...
    @overload
    def destination_rates(self, **params: Unpack[SpotheroDestinationRatesTextResponseParams]) -> str: ...
    @overload
    def destination_rates(self, **params: Unpack[SpotheroDestinationRatesDefaultParams]) -> SpotheroDestinationRatesResponse: ...
    @overload
    def events(self, **params: Unpack[SpotheroEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[SpotheroEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[SpotheroEventsDefaultParams]) -> SpotheroEventsResponse: ...
    @overload
    def events_nearby(self, **params: Unpack[SpotheroEventsNearbyStreamParams]) -> BinaryIO: ...
    @overload
    def events_nearby(self, **params: Unpack[SpotheroEventsNearbyTextResponseParams]) -> str: ...
    @overload
    def events_nearby(self, **params: Unpack[SpotheroEventsNearbyDefaultParams]) -> SpotheroEventsNearbyResponse: ...
    @overload
    def events_search(self, **params: Unpack[SpotheroEventsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def events_search(self, **params: Unpack[SpotheroEventsSearchTextResponseParams]) -> str: ...
    @overload
    def events_search(self, **params: Unpack[SpotheroEventsSearchDefaultParams]) -> SpotheroEventsSearchResponse: ...
    @overload
    def event(self, **params: Unpack[SpotheroEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[SpotheroEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[SpotheroEventDefaultParams]) -> SpotheroEventResponse: ...
    @overload
    def event_details(self, **params: Unpack[SpotheroEventDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def event_details(self, **params: Unpack[SpotheroEventDetailsTextResponseParams]) -> str: ...
    @overload
    def event_details(self, **params: Unpack[SpotheroEventDetailsDefaultParams]) -> SpotheroEventDetailsResponse: ...
    @overload
    def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupStreamParams]) -> BinaryIO: ...
    @overload
    def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupTextResponseParams]) -> str: ...
    @overload
    def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupDefaultParams]) -> SpotheroFacilitiesLookupResponse: ...
    @overload
    def facility(self, **params: Unpack[SpotheroFacilityStreamParams]) -> BinaryIO: ...
    @overload
    def facility(self, **params: Unpack[SpotheroFacilityTextResponseParams]) -> str: ...
    @overload
    def facility(self, **params: Unpack[SpotheroFacilityDefaultParams]) -> SpotheroFacilityResponse: ...
    @overload
    def facility_details(self, **params: Unpack[SpotheroFacilityDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def facility_details(self, **params: Unpack[SpotheroFacilityDetailsTextResponseParams]) -> str: ...
    @overload
    def facility_details(self, **params: Unpack[SpotheroFacilityDetailsDefaultParams]) -> SpotheroFacilityDetailsResponse: ...
    @overload
    def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyStreamParams]) -> BinaryIO: ...
    @overload
    def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyTextResponseParams]) -> str: ...
    @overload
    def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyDefaultParams]) -> SpotheroFacilityMonthlyResponse: ...
    @overload
    def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsTextResponseParams]) -> str: ...
    @overload
    def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsDefaultParams]) -> SpotheroFacilityReviewsResponse: ...
    @overload
    def facility_transient(self, **params: Unpack[SpotheroFacilityTransientStreamParams]) -> BinaryIO: ...
    @overload
    def facility_transient(self, **params: Unpack[SpotheroFacilityTransientTextResponseParams]) -> str: ...
    @overload
    def facility_transient(self, **params: Unpack[SpotheroFacilityTransientDefaultParams]) -> SpotheroFacilityTransientResponse: ...
    @overload
    def monthly_search(self, **params: Unpack[SpotheroMonthlySearchStreamParams]) -> BinaryIO: ...
    @overload
    def monthly_search(self, **params: Unpack[SpotheroMonthlySearchTextResponseParams]) -> str: ...
    @overload
    def monthly_search(self, **params: Unpack[SpotheroMonthlySearchDefaultParams]) -> SpotheroMonthlySearchResponse: ...
    @overload
    def performers(self, **params: Unpack[SpotheroPerformersStreamParams]) -> BinaryIO: ...
    @overload
    def performers(self, **params: Unpack[SpotheroPerformersTextResponseParams]) -> str: ...
    @overload
    def performers(self, **params: Unpack[SpotheroPerformersDefaultParams]) -> SpotheroPerformersResponse: ...
    @overload
    def performers_search(self, **params: Unpack[SpotheroPerformersSearchStreamParams]) -> BinaryIO: ...
    @overload
    def performers_search(self, **params: Unpack[SpotheroPerformersSearchTextResponseParams]) -> str: ...
    @overload
    def performers_search(self, **params: Unpack[SpotheroPerformersSearchDefaultParams]) -> SpotheroPerformersSearchResponse: ...
    @overload
    def performer(self, **params: Unpack[SpotheroPerformerStreamParams]) -> BinaryIO: ...
    @overload
    def performer(self, **params: Unpack[SpotheroPerformerTextResponseParams]) -> str: ...
    @overload
    def performer(self, **params: Unpack[SpotheroPerformerDefaultParams]) -> SpotheroPerformerResponse: ...
    @overload
    def search_params(self, **params: Unpack[SpotheroSearchParamsStreamParams]) -> BinaryIO: ...
    @overload
    def search_params(self, **params: Unpack[SpotheroSearchParamsTextResponseParams]) -> str: ...
    @overload
    def search_params(self, **params: Unpack[SpotheroSearchParamsDefaultParams]) -> SpotheroSearchParamsResponse: ...
    @overload
    def transient_search(self, **params: Unpack[SpotheroTransientSearchStreamParams]) -> BinaryIO: ...
    @overload
    def transient_search(self, **params: Unpack[SpotheroTransientSearchTextResponseParams]) -> str: ...
    @overload
    def transient_search(self, **params: Unpack[SpotheroTransientSearchDefaultParams]) -> SpotheroTransientSearchResponse: ...

class AsyncSpotHeroClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSpotHeroClient: ...
    spothero: _AsyncSpotheroGroup
    @overload
    async def airport_search(self, **params: Unpack[SpotheroAirportSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_search(self, **params: Unpack[SpotheroAirportSearchTextResponseParams]) -> str: ...
    @overload
    async def airport_search(self, **params: Unpack[SpotheroAirportSearchDefaultParams]) -> SpotheroAirportSearchResponse: ...
    @overload
    async def airports(self, **params: Unpack[SpotheroAirportsStreamParams]) -> BinaryIO: ...
    @overload
    async def airports(self, **params: Unpack[SpotheroAirportsTextResponseParams]) -> str: ...
    @overload
    async def airports(self, **params: Unpack[SpotheroAirportsDefaultParams]) -> SpotheroAirportsResponse: ...
    @overload
    async def airport(self, **params: Unpack[SpotheroAirportStreamParams]) -> BinaryIO: ...
    @overload
    async def airport(self, **params: Unpack[SpotheroAirportTextResponseParams]) -> str: ...
    @overload
    async def airport(self, **params: Unpack[SpotheroAirportDefaultParams]) -> SpotheroAirportResponse: ...
    @overload
    async def cities(self, **params: Unpack[SpotheroCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[SpotheroCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[SpotheroCitiesDefaultParams]) -> SpotheroCitiesResponse: ...
    @overload
    async def city(self, **params: Unpack[SpotheroCityStreamParams]) -> BinaryIO: ...
    @overload
    async def city(self, **params: Unpack[SpotheroCityTextResponseParams]) -> str: ...
    @overload
    async def city(self, **params: Unpack[SpotheroCityDefaultParams]) -> SpotheroCityResponse: ...
    @overload
    async def city_destination(self, **params: Unpack[SpotheroCityDestinationStreamParams]) -> BinaryIO: ...
    @overload
    async def city_destination(self, **params: Unpack[SpotheroCityDestinationTextResponseParams]) -> str: ...
    @overload
    async def city_destination(self, **params: Unpack[SpotheroCityDestinationDefaultParams]) -> SpotheroCityDestinationResponse: ...
    @overload
    async def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesTextResponseParams]) -> str: ...
    @overload
    async def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesDefaultParams]) -> SpotheroDestinationCategoriesResponse: ...
    @overload
    async def destinations(self, **params: Unpack[SpotheroDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def destinations(self, **params: Unpack[SpotheroDestinationsTextResponseParams]) -> str: ...
    @overload
    async def destinations(self, **params: Unpack[SpotheroDestinationsDefaultParams]) -> SpotheroDestinationsResponse: ...
    @overload
    async def destination(self, **params: Unpack[SpotheroDestinationStreamParams]) -> BinaryIO: ...
    @overload
    async def destination(self, **params: Unpack[SpotheroDestinationTextResponseParams]) -> str: ...
    @overload
    async def destination(self, **params: Unpack[SpotheroDestinationDefaultParams]) -> SpotheroDestinationResponse: ...
    @overload
    async def destination_rates(self, **params: Unpack[SpotheroDestinationRatesStreamParams]) -> BinaryIO: ...
    @overload
    async def destination_rates(self, **params: Unpack[SpotheroDestinationRatesTextResponseParams]) -> str: ...
    @overload
    async def destination_rates(self, **params: Unpack[SpotheroDestinationRatesDefaultParams]) -> SpotheroDestinationRatesResponse: ...
    @overload
    async def events(self, **params: Unpack[SpotheroEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[SpotheroEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[SpotheroEventsDefaultParams]) -> SpotheroEventsResponse: ...
    @overload
    async def events_nearby(self, **params: Unpack[SpotheroEventsNearbyStreamParams]) -> BinaryIO: ...
    @overload
    async def events_nearby(self, **params: Unpack[SpotheroEventsNearbyTextResponseParams]) -> str: ...
    @overload
    async def events_nearby(self, **params: Unpack[SpotheroEventsNearbyDefaultParams]) -> SpotheroEventsNearbyResponse: ...
    @overload
    async def events_search(self, **params: Unpack[SpotheroEventsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def events_search(self, **params: Unpack[SpotheroEventsSearchTextResponseParams]) -> str: ...
    @overload
    async def events_search(self, **params: Unpack[SpotheroEventsSearchDefaultParams]) -> SpotheroEventsSearchResponse: ...
    @overload
    async def event(self, **params: Unpack[SpotheroEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[SpotheroEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[SpotheroEventDefaultParams]) -> SpotheroEventResponse: ...
    @overload
    async def event_details(self, **params: Unpack[SpotheroEventDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def event_details(self, **params: Unpack[SpotheroEventDetailsTextResponseParams]) -> str: ...
    @overload
    async def event_details(self, **params: Unpack[SpotheroEventDetailsDefaultParams]) -> SpotheroEventDetailsResponse: ...
    @overload
    async def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupTextResponseParams]) -> str: ...
    @overload
    async def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupDefaultParams]) -> SpotheroFacilitiesLookupResponse: ...
    @overload
    async def facility(self, **params: Unpack[SpotheroFacilityStreamParams]) -> BinaryIO: ...
    @overload
    async def facility(self, **params: Unpack[SpotheroFacilityTextResponseParams]) -> str: ...
    @overload
    async def facility(self, **params: Unpack[SpotheroFacilityDefaultParams]) -> SpotheroFacilityResponse: ...
    @overload
    async def facility_details(self, **params: Unpack[SpotheroFacilityDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_details(self, **params: Unpack[SpotheroFacilityDetailsTextResponseParams]) -> str: ...
    @overload
    async def facility_details(self, **params: Unpack[SpotheroFacilityDetailsDefaultParams]) -> SpotheroFacilityDetailsResponse: ...
    @overload
    async def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyTextResponseParams]) -> str: ...
    @overload
    async def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyDefaultParams]) -> SpotheroFacilityMonthlyResponse: ...
    @overload
    async def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsTextResponseParams]) -> str: ...
    @overload
    async def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsDefaultParams]) -> SpotheroFacilityReviewsResponse: ...
    @overload
    async def facility_transient(self, **params: Unpack[SpotheroFacilityTransientStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_transient(self, **params: Unpack[SpotheroFacilityTransientTextResponseParams]) -> str: ...
    @overload
    async def facility_transient(self, **params: Unpack[SpotheroFacilityTransientDefaultParams]) -> SpotheroFacilityTransientResponse: ...
    @overload
    async def monthly_search(self, **params: Unpack[SpotheroMonthlySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def monthly_search(self, **params: Unpack[SpotheroMonthlySearchTextResponseParams]) -> str: ...
    @overload
    async def monthly_search(self, **params: Unpack[SpotheroMonthlySearchDefaultParams]) -> SpotheroMonthlySearchResponse: ...
    @overload
    async def performers(self, **params: Unpack[SpotheroPerformersStreamParams]) -> BinaryIO: ...
    @overload
    async def performers(self, **params: Unpack[SpotheroPerformersTextResponseParams]) -> str: ...
    @overload
    async def performers(self, **params: Unpack[SpotheroPerformersDefaultParams]) -> SpotheroPerformersResponse: ...
    @overload
    async def performers_search(self, **params: Unpack[SpotheroPerformersSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def performers_search(self, **params: Unpack[SpotheroPerformersSearchTextResponseParams]) -> str: ...
    @overload
    async def performers_search(self, **params: Unpack[SpotheroPerformersSearchDefaultParams]) -> SpotheroPerformersSearchResponse: ...
    @overload
    async def performer(self, **params: Unpack[SpotheroPerformerStreamParams]) -> BinaryIO: ...
    @overload
    async def performer(self, **params: Unpack[SpotheroPerformerTextResponseParams]) -> str: ...
    @overload
    async def performer(self, **params: Unpack[SpotheroPerformerDefaultParams]) -> SpotheroPerformerResponse: ...
    @overload
    async def search_params(self, **params: Unpack[SpotheroSearchParamsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_params(self, **params: Unpack[SpotheroSearchParamsTextResponseParams]) -> str: ...
    @overload
    async def search_params(self, **params: Unpack[SpotheroSearchParamsDefaultParams]) -> SpotheroSearchParamsResponse: ...
    @overload
    async def transient_search(self, **params: Unpack[SpotheroTransientSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def transient_search(self, **params: Unpack[SpotheroTransientSearchTextResponseParams]) -> str: ...
    @overload
    async def transient_search(self, **params: Unpack[SpotheroTransientSearchDefaultParams]) -> SpotheroTransientSearchResponse: ...

class _AsyncSpotheroGroup:
    @overload
    async def airport_search(self, **params: Unpack[SpotheroAirportSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_search(self, **params: Unpack[SpotheroAirportSearchTextResponseParams]) -> str: ...
    @overload
    async def airport_search(self, **params: Unpack[SpotheroAirportSearchDefaultParams]) -> SpotheroAirportSearchResponse: ...
    @overload
    async def airports(self, **params: Unpack[SpotheroAirportsStreamParams]) -> BinaryIO: ...
    @overload
    async def airports(self, **params: Unpack[SpotheroAirportsTextResponseParams]) -> str: ...
    @overload
    async def airports(self, **params: Unpack[SpotheroAirportsDefaultParams]) -> SpotheroAirportsResponse: ...
    @overload
    async def airport(self, **params: Unpack[SpotheroAirportStreamParams]) -> BinaryIO: ...
    @overload
    async def airport(self, **params: Unpack[SpotheroAirportTextResponseParams]) -> str: ...
    @overload
    async def airport(self, **params: Unpack[SpotheroAirportDefaultParams]) -> SpotheroAirportResponse: ...
    @overload
    async def cities(self, **params: Unpack[SpotheroCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[SpotheroCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[SpotheroCitiesDefaultParams]) -> SpotheroCitiesResponse: ...
    @overload
    async def city(self, **params: Unpack[SpotheroCityStreamParams]) -> BinaryIO: ...
    @overload
    async def city(self, **params: Unpack[SpotheroCityTextResponseParams]) -> str: ...
    @overload
    async def city(self, **params: Unpack[SpotheroCityDefaultParams]) -> SpotheroCityResponse: ...
    @overload
    async def city_destination(self, **params: Unpack[SpotheroCityDestinationStreamParams]) -> BinaryIO: ...
    @overload
    async def city_destination(self, **params: Unpack[SpotheroCityDestinationTextResponseParams]) -> str: ...
    @overload
    async def city_destination(self, **params: Unpack[SpotheroCityDestinationDefaultParams]) -> SpotheroCityDestinationResponse: ...
    @overload
    async def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesTextResponseParams]) -> str: ...
    @overload
    async def destination_categories(self, **params: Unpack[SpotheroDestinationCategoriesDefaultParams]) -> SpotheroDestinationCategoriesResponse: ...
    @overload
    async def destinations(self, **params: Unpack[SpotheroDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def destinations(self, **params: Unpack[SpotheroDestinationsTextResponseParams]) -> str: ...
    @overload
    async def destinations(self, **params: Unpack[SpotheroDestinationsDefaultParams]) -> SpotheroDestinationsResponse: ...
    @overload
    async def destination(self, **params: Unpack[SpotheroDestinationStreamParams]) -> BinaryIO: ...
    @overload
    async def destination(self, **params: Unpack[SpotheroDestinationTextResponseParams]) -> str: ...
    @overload
    async def destination(self, **params: Unpack[SpotheroDestinationDefaultParams]) -> SpotheroDestinationResponse: ...
    @overload
    async def destination_rates(self, **params: Unpack[SpotheroDestinationRatesStreamParams]) -> BinaryIO: ...
    @overload
    async def destination_rates(self, **params: Unpack[SpotheroDestinationRatesTextResponseParams]) -> str: ...
    @overload
    async def destination_rates(self, **params: Unpack[SpotheroDestinationRatesDefaultParams]) -> SpotheroDestinationRatesResponse: ...
    @overload
    async def events(self, **params: Unpack[SpotheroEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[SpotheroEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[SpotheroEventsDefaultParams]) -> SpotheroEventsResponse: ...
    @overload
    async def events_nearby(self, **params: Unpack[SpotheroEventsNearbyStreamParams]) -> BinaryIO: ...
    @overload
    async def events_nearby(self, **params: Unpack[SpotheroEventsNearbyTextResponseParams]) -> str: ...
    @overload
    async def events_nearby(self, **params: Unpack[SpotheroEventsNearbyDefaultParams]) -> SpotheroEventsNearbyResponse: ...
    @overload
    async def events_search(self, **params: Unpack[SpotheroEventsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def events_search(self, **params: Unpack[SpotheroEventsSearchTextResponseParams]) -> str: ...
    @overload
    async def events_search(self, **params: Unpack[SpotheroEventsSearchDefaultParams]) -> SpotheroEventsSearchResponse: ...
    @overload
    async def event(self, **params: Unpack[SpotheroEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[SpotheroEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[SpotheroEventDefaultParams]) -> SpotheroEventResponse: ...
    @overload
    async def event_details(self, **params: Unpack[SpotheroEventDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def event_details(self, **params: Unpack[SpotheroEventDetailsTextResponseParams]) -> str: ...
    @overload
    async def event_details(self, **params: Unpack[SpotheroEventDetailsDefaultParams]) -> SpotheroEventDetailsResponse: ...
    @overload
    async def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupTextResponseParams]) -> str: ...
    @overload
    async def facilities_lookup(self, **params: Unpack[SpotheroFacilitiesLookupDefaultParams]) -> SpotheroFacilitiesLookupResponse: ...
    @overload
    async def facility(self, **params: Unpack[SpotheroFacilityStreamParams]) -> BinaryIO: ...
    @overload
    async def facility(self, **params: Unpack[SpotheroFacilityTextResponseParams]) -> str: ...
    @overload
    async def facility(self, **params: Unpack[SpotheroFacilityDefaultParams]) -> SpotheroFacilityResponse: ...
    @overload
    async def facility_details(self, **params: Unpack[SpotheroFacilityDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_details(self, **params: Unpack[SpotheroFacilityDetailsTextResponseParams]) -> str: ...
    @overload
    async def facility_details(self, **params: Unpack[SpotheroFacilityDetailsDefaultParams]) -> SpotheroFacilityDetailsResponse: ...
    @overload
    async def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyTextResponseParams]) -> str: ...
    @overload
    async def facility_monthly(self, **params: Unpack[SpotheroFacilityMonthlyDefaultParams]) -> SpotheroFacilityMonthlyResponse: ...
    @overload
    async def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsTextResponseParams]) -> str: ...
    @overload
    async def facility_reviews(self, **params: Unpack[SpotheroFacilityReviewsDefaultParams]) -> SpotheroFacilityReviewsResponse: ...
    @overload
    async def facility_transient(self, **params: Unpack[SpotheroFacilityTransientStreamParams]) -> BinaryIO: ...
    @overload
    async def facility_transient(self, **params: Unpack[SpotheroFacilityTransientTextResponseParams]) -> str: ...
    @overload
    async def facility_transient(self, **params: Unpack[SpotheroFacilityTransientDefaultParams]) -> SpotheroFacilityTransientResponse: ...
    @overload
    async def monthly_search(self, **params: Unpack[SpotheroMonthlySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def monthly_search(self, **params: Unpack[SpotheroMonthlySearchTextResponseParams]) -> str: ...
    @overload
    async def monthly_search(self, **params: Unpack[SpotheroMonthlySearchDefaultParams]) -> SpotheroMonthlySearchResponse: ...
    @overload
    async def performers(self, **params: Unpack[SpotheroPerformersStreamParams]) -> BinaryIO: ...
    @overload
    async def performers(self, **params: Unpack[SpotheroPerformersTextResponseParams]) -> str: ...
    @overload
    async def performers(self, **params: Unpack[SpotheroPerformersDefaultParams]) -> SpotheroPerformersResponse: ...
    @overload
    async def performers_search(self, **params: Unpack[SpotheroPerformersSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def performers_search(self, **params: Unpack[SpotheroPerformersSearchTextResponseParams]) -> str: ...
    @overload
    async def performers_search(self, **params: Unpack[SpotheroPerformersSearchDefaultParams]) -> SpotheroPerformersSearchResponse: ...
    @overload
    async def performer(self, **params: Unpack[SpotheroPerformerStreamParams]) -> BinaryIO: ...
    @overload
    async def performer(self, **params: Unpack[SpotheroPerformerTextResponseParams]) -> str: ...
    @overload
    async def performer(self, **params: Unpack[SpotheroPerformerDefaultParams]) -> SpotheroPerformerResponse: ...
    @overload
    async def search_params(self, **params: Unpack[SpotheroSearchParamsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_params(self, **params: Unpack[SpotheroSearchParamsTextResponseParams]) -> str: ...
    @overload
    async def search_params(self, **params: Unpack[SpotheroSearchParamsDefaultParams]) -> SpotheroSearchParamsResponse: ...
    @overload
    async def transient_search(self, **params: Unpack[SpotheroTransientSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def transient_search(self, **params: Unpack[SpotheroTransientSearchTextResponseParams]) -> str: ...
    @overload
    async def transient_search(self, **params: Unpack[SpotheroTransientSearchDefaultParams]) -> SpotheroTransientSearchResponse: ...

SpotheroAirportSearchDefaultParams = TypedDict('SpotheroAirportSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'iata': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
    'page_size': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

SpotheroAirportSearchTextResponseParams = TypedDict('SpotheroAirportSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'iata': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
    'page_size': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

SpotheroAirportSearchStreamParams = TypedDict('SpotheroAirportSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'iata': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
    'page_size': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

SpotheroAirportsDefaultParams = TypedDict('SpotheroAirportsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SpotheroAirportsTextResponseParams = TypedDict('SpotheroAirportsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SpotheroAirportsStreamParams = TypedDict('SpotheroAirportsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SpotheroAirportDefaultParams = TypedDict('SpotheroAirportDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'iata': Required[str],
}, total=False)

SpotheroAirportTextResponseParams = TypedDict('SpotheroAirportTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'iata': Required[str],
}, total=False)

SpotheroAirportStreamParams = TypedDict('SpotheroAirportStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'iata': Required[str],
}, total=False)

SpotheroCitiesDefaultParams = TypedDict('SpotheroCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
}, total=False)

SpotheroCitiesTextResponseParams = TypedDict('SpotheroCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
}, total=False)

SpotheroCitiesStreamParams = TypedDict('SpotheroCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
}, total=False)

SpotheroCityDefaultParams = TypedDict('SpotheroCityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroCityTextResponseParams = TypedDict('SpotheroCityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroCityStreamParams = TypedDict('SpotheroCityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroCityDestinationDefaultParams = TypedDict('SpotheroCityDestinationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city': Required[str],
    'slug': Required[str],
}, total=False)

SpotheroCityDestinationTextResponseParams = TypedDict('SpotheroCityDestinationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city': Required[str],
    'slug': Required[str],
}, total=False)

SpotheroCityDestinationStreamParams = TypedDict('SpotheroCityDestinationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city': Required[str],
    'slug': Required[str],
}, total=False)

SpotheroDestinationCategoriesDefaultParams = TypedDict('SpotheroDestinationCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SpotheroDestinationCategoriesTextResponseParams = TypedDict('SpotheroDestinationCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SpotheroDestinationCategoriesStreamParams = TypedDict('SpotheroDestinationCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SpotheroDestinationsDefaultParams = TypedDict('SpotheroDestinationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[int],
    'category': NotRequired[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '47', '48', '49', '82', '83', '84', '117', '150', 'neighborhood', 'theaters-and-venues', 'landmark', 'airport', 'hotel', 'restaurant', 'points-of-interest', 'university-parking', 'stadium', 'festival', 'office-buildings', 'boroughs', 'businesses', 'fitness', 'condo-buildings', 'intersections', 'parking-spots', 'addresses', 'zip-codes', 'travel', 'cities', 'Cruise']],
    'title': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroDestinationsTextResponseParams = TypedDict('SpotheroDestinationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[int],
    'category': NotRequired[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '47', '48', '49', '82', '83', '84', '117', '150', 'neighborhood', 'theaters-and-venues', 'landmark', 'airport', 'hotel', 'restaurant', 'points-of-interest', 'university-parking', 'stadium', 'festival', 'office-buildings', 'boroughs', 'businesses', 'fitness', 'condo-buildings', 'intersections', 'parking-spots', 'addresses', 'zip-codes', 'travel', 'cities', 'Cruise']],
    'title': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroDestinationsStreamParams = TypedDict('SpotheroDestinationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[int],
    'category': NotRequired[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '47', '48', '49', '82', '83', '84', '117', '150', 'neighborhood', 'theaters-and-venues', 'landmark', 'airport', 'hotel', 'restaurant', 'points-of-interest', 'university-parking', 'stadium', 'festival', 'office-buildings', 'boroughs', 'businesses', 'fitness', 'condo-buildings', 'intersections', 'parking-spots', 'addresses', 'zip-codes', 'travel', 'cities', 'Cruise']],
    'title': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroDestinationDefaultParams = TypedDict('SpotheroDestinationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroDestinationTextResponseParams = TypedDict('SpotheroDestinationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroDestinationStreamParams = TypedDict('SpotheroDestinationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroDestinationRatesDefaultParams = TypedDict('SpotheroDestinationRatesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroDestinationRatesTextResponseParams = TypedDict('SpotheroDestinationRatesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroDestinationRatesStreamParams = TypedDict('SpotheroDestinationRatesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroEventsDefaultParams = TypedDict('SpotheroEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'destination_id': NotRequired[int],
    'city': NotRequired[str],
    'ordering': NotRequired[Literal['starts', '-starts', 'ends', '-ends', 'title', '-title']],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroEventsTextResponseParams = TypedDict('SpotheroEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'destination_id': NotRequired[int],
    'city': NotRequired[str],
    'ordering': NotRequired[Literal['starts', '-starts', 'ends', '-ends', 'title', '-title']],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroEventsStreamParams = TypedDict('SpotheroEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'destination_id': NotRequired[int],
    'city': NotRequired[str],
    'ordering': NotRequired[Literal['starts', '-starts', 'ends', '-ends', 'title', '-title']],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroEventsNearbyDefaultParams = TypedDict('SpotheroEventsNearbyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[str],
    'lon': Required[str],
    'country': NotRequired[Literal['us', 'ca']],
    'limit': NotRequired[int],
}, total=False)

SpotheroEventsNearbyTextResponseParams = TypedDict('SpotheroEventsNearbyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[str],
    'lon': Required[str],
    'country': NotRequired[Literal['us', 'ca']],
    'limit': NotRequired[int],
}, total=False)

SpotheroEventsNearbyStreamParams = TypedDict('SpotheroEventsNearbyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[str],
    'lon': Required[str],
    'country': NotRequired[Literal['us', 'ca']],
    'limit': NotRequired[int],
}, total=False)

SpotheroEventsSearchDefaultParams = TypedDict('SpotheroEventsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'limit': NotRequired[int],
    'ends': NotRequired[str],
}, total=False)

SpotheroEventsSearchTextResponseParams = TypedDict('SpotheroEventsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'limit': NotRequired[int],
    'ends': NotRequired[str],
}, total=False)

SpotheroEventsSearchStreamParams = TypedDict('SpotheroEventsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'limit': NotRequired[int],
    'ends': NotRequired[str],
}, total=False)

SpotheroEventDefaultParams = TypedDict('SpotheroEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroEventTextResponseParams = TypedDict('SpotheroEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroEventStreamParams = TypedDict('SpotheroEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroEventDetailsDefaultParams = TypedDict('SpotheroEventDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroEventDetailsTextResponseParams = TypedDict('SpotheroEventDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroEventDetailsStreamParams = TypedDict('SpotheroEventDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroFacilitiesLookupDefaultParams = TypedDict('SpotheroFacilitiesLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroFacilitiesLookupTextResponseParams = TypedDict('SpotheroFacilitiesLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroFacilitiesLookupStreamParams = TypedDict('SpotheroFacilitiesLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroFacilityDefaultParams = TypedDict('SpotheroFacilityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroFacilityTextResponseParams = TypedDict('SpotheroFacilityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroFacilityStreamParams = TypedDict('SpotheroFacilityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroFacilityDetailsDefaultParams = TypedDict('SpotheroFacilityDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroFacilityDetailsTextResponseParams = TypedDict('SpotheroFacilityDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroFacilityDetailsStreamParams = TypedDict('SpotheroFacilityDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroFacilityMonthlyDefaultParams = TypedDict('SpotheroFacilityMonthlyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'starts': NotRequired[str],
}, total=False)

SpotheroFacilityMonthlyTextResponseParams = TypedDict('SpotheroFacilityMonthlyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'starts': NotRequired[str],
}, total=False)

SpotheroFacilityMonthlyStreamParams = TypedDict('SpotheroFacilityMonthlyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'starts': NotRequired[str],
}, total=False)

SpotheroFacilityReviewsDefaultParams = TypedDict('SpotheroFacilityReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'page': NotRequired[int],
}, total=False)

SpotheroFacilityReviewsTextResponseParams = TypedDict('SpotheroFacilityReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'page': NotRequired[int],
}, total=False)

SpotheroFacilityReviewsStreamParams = TypedDict('SpotheroFacilityReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'page': NotRequired[int],
}, total=False)

SpotheroFacilityTransientDefaultParams = TypedDict('SpotheroFacilityTransientDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
}, total=False)

SpotheroFacilityTransientTextResponseParams = TypedDict('SpotheroFacilityTransientTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
}, total=False)

SpotheroFacilityTransientStreamParams = TypedDict('SpotheroFacilityTransientStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'oversize': NotRequired[bool],
}, total=False)

SpotheroMonthlySearchDefaultParams = TypedDict('SpotheroMonthlySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'sort_by': NotRequired[Literal['relevance']],
    'after': NotRequired[str],
}, total=False)

SpotheroMonthlySearchTextResponseParams = TypedDict('SpotheroMonthlySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'sort_by': NotRequired[Literal['relevance']],
    'after': NotRequired[str],
}, total=False)

SpotheroMonthlySearchStreamParams = TypedDict('SpotheroMonthlySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'sort_by': NotRequired[Literal['relevance']],
    'after': NotRequired[str],
}, total=False)

SpotheroPerformersDefaultParams = TypedDict('SpotheroPerformersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroPerformersTextResponseParams = TypedDict('SpotheroPerformersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroPerformersStreamParams = TypedDict('SpotheroPerformersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

SpotheroPerformersSearchDefaultParams = TypedDict('SpotheroPerformersSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

SpotheroPerformersSearchTextResponseParams = TypedDict('SpotheroPerformersSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

SpotheroPerformersSearchStreamParams = TypedDict('SpotheroPerformersSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

SpotheroPerformerDefaultParams = TypedDict('SpotheroPerformerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SpotheroPerformerTextResponseParams = TypedDict('SpotheroPerformerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SpotheroPerformerStreamParams = TypedDict('SpotheroPerformerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SpotheroSearchParamsDefaultParams = TypedDict('SpotheroSearchParamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'monthly': NotRequired[bool],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
}, total=False)

SpotheroSearchParamsTextResponseParams = TypedDict('SpotheroSearchParamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'monthly': NotRequired[bool],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
}, total=False)

SpotheroSearchParamsStreamParams = TypedDict('SpotheroSearchParamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'lat': NotRequired[str],
    'lon': NotRequired[str],
    'monthly': NotRequired[bool],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
}, total=False)

SpotheroTransientSearchDefaultParams = TypedDict('SpotheroTransientSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'after': NotRequired[str],
    'overflow_candidates': NotRequired[str],
}, total=False)

SpotheroTransientSearchTextResponseParams = TypedDict('SpotheroTransientSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'after': NotRequired[str],
    'overflow_candidates': NotRequired[str],
}, total=False)

SpotheroTransientSearchStreamParams = TypedDict('SpotheroTransientSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[str],
    'lon': Required[str],
    'starts': NotRequired[str],
    'ends': NotRequired[str],
    'page_size': NotRequired[int],
    'oversize': NotRequired[Literal['true', 'false']],
    'max_distance_meters': NotRequired[int],
    'include_walking_distance': NotRequired[Literal['true', 'false']],
    'show_unavailable': NotRequired[Literal['true', 'false']],
    'after': NotRequired[str],
    'overflow_candidates': NotRequired[str],
}, total=False)
