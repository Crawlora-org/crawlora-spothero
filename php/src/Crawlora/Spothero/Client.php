<?php

declare(strict_types=1);

namespace Crawlora\Spothero;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'spothero';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 27;
    public const OPERATION_IDS = ["spothero-airport", "spothero-airport-search", "spothero-airports", "spothero-cities", "spothero-city", "spothero-city-destination", "spothero-destination", "spothero-destination-categories", "spothero-destination-rates", "spothero-destinations", "spothero-event", "spothero-event-details", "spothero-events", "spothero-events-nearby", "spothero-events-search", "spothero-facilities-lookup", "spothero-facility", "spothero-facility-details", "spothero-facility-monthly", "spothero-facility-reviews", "spothero-facility-transient", "spothero-monthly-search", "spothero-performer", "spothero-performers", "spothero-performers-search", "spothero-search-params", "spothero-transient-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"spothero-airport": {"bodyParam": null, "bodyRequired": false, "id": "spothero-airport", "method": "GET", "params": [{"description": "Three-letter airport code from spothero-airports, e.g. JFK", "in": "path", "name": "iata", "required": true, "type": "string", "x-example": "JFK"}], "path": "/spothero/airports/{iata}", "pathParams": ["iata"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-airport-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-airport-search", "method": "GET", "params": [{"description": "Three-letter airport code from spothero-airports, e.g. JFK", "in": "query", "name": "iata", "required": true, "type": "string", "x-example": "JFK"}, {"description": "Drop-off, ISO-8601 local date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Pick-up, ISO-8601 local date-time", "in": "query", "name": "ends", "type": "string"}, {"description": "Price for an oversize vehicle", "in": "query", "name": "oversize", "type": "boolean"}, {"description": "Results per page, 1 to 200", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Cursor: the after value of the previous page's @next link", "in": "query", "name": "after", "type": "string"}], "path": "/spothero/airport-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "iata", "required": true, "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "oversize", "type": "boolean"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-airports": {"bodyParam": null, "bodyRequired": false, "id": "spothero-airports", "method": "GET", "params": [], "path": "/spothero/airports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-cities": {"bodyParam": null, "bodyRequired": false, "id": "spothero-cities", "method": "GET", "params": [{"description": "Latitude; with lon, sorts by distance", "in": "query", "name": "lat", "type": "string"}, {"description": "Longitude; with lat, sorts by distance", "in": "query", "name": "lon", "type": "string"}, {"description": "Distance order, only with lat/lon", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"description": "Maximum cities, 1 to 500", "in": "query", "name": "limit", "type": "integer"}], "path": "/spothero/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "type": "string"}, {"in": "query", "name": "lon", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-city": {"bodyParam": null, "bodyRequired": false, "id": "spothero-city", "method": "GET", "params": [{"description": "SpotHero city id from spothero-cities", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 15}], "path": "/spothero/cities/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-city-destination": {"bodyParam": null, "bodyRequired": false, "id": "spothero-city-destination", "method": "GET", "params": [{"description": "City slug from spothero-cities, e.g. nyc", "in": "query", "name": "city", "required": true, "type": "string", "x-example": "nyc"}, {"description": "Destination slug, e.g. national-parking", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "national-parking"}], "path": "/spothero/city-destination", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-destination": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destination", "method": "GET", "params": [{"description": "SpotHero destination id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 78615}], "path": "/spothero/destinations/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-destination-categories": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destination-categories", "method": "GET", "params": [], "path": "/spothero/destination-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-destination-rates": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destination-rates", "method": "GET", "params": [{"description": "SpotHero destination id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 78615}], "path": "/spothero/destinations/{id}/rates", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-destinations": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destinations", "method": "GET", "params": [{"description": "City id from spothero-cities", "in": "query", "name": "city_id", "type": "integer"}, {"description": "Category id or slug from spothero-destination-categories", "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "47", "48", "49", "82", "83", "84", "117", "150", "neighborhood", "theaters-and-venues", "landmark", "airport", "hotel", "restaurant", "points-of-interest", "university-parking", "stadium", "festival", "office-buildings", "boroughs", "businesses", "fitness", "condo-buildings", "intersections", "parking-spots", "addresses", "zip-codes", "travel", "cities", "Cruise"], "in": "query", "name": "category", "type": "string"}, {"description": "Case-insensitive title substring", "in": "query", "name": "title", "type": "string"}, {"description": "1-based page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Destinations per page, 1 to 100, default 20", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "47", "48", "49", "82", "83", "84", "117", "150", "neighborhood", "theaters-and-venues", "landmark", "airport", "hotel", "restaurant", "points-of-interest", "university-parking", "stadium", "festival", "office-buildings", "boroughs", "businesses", "fitness", "condo-buildings", "intersections", "parking-spots", "addresses", "zip-codes", "travel", "cities", "Cruise"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "title", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-event": {"bodyParam": null, "bodyRequired": false, "id": "spothero-event", "method": "GET", "params": [{"description": "SpotHero event id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 1435960}], "path": "/spothero/events/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-event-details": {"bodyParam": null, "bodyRequired": false, "id": "spothero-event-details", "method": "GET", "params": [{"description": "SpotHero event id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 1393592}], "path": "/spothero/events/{id}/details", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-events": {"bodyParam": null, "bodyRequired": false, "id": "spothero-events", "method": "GET", "params": [{"description": "SpotHero destination id from spothero-destinations", "in": "query", "name": "destination_id", "type": "integer", "x-example": 745}, {"description": "City slug or id from spothero-cities, e.g. nyc or 15", "in": "query", "name": "city", "type": "string", "x-example": "nyc"}, {"description": "Sort order, default starts; a leading minus reverses it", "enum": ["starts", "-starts", "ends", "-ends", "title", "-title"], "in": "query", "name": "ordering", "type": "string"}, {"description": "Events starting at or after, date or ISO-8601 date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Events starting before, date or ISO-8601 date-time", "in": "query", "name": "ends", "type": "string"}, {"description": "1-based page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Events per page, 1 to 100, default 20", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "destination_id", "type": "integer"}, {"in": "query", "name": "city", "type": "string"}, {"enum": ["starts", "-starts", "ends", "-ends", "title", "-title"], "in": "query", "name": "ordering", "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-events-nearby": {"bodyParam": null, "bodyRequired": false, "id": "spothero-events-nearby", "method": "GET", "params": [{"description": "Latitude in decimal degrees", "in": "query", "name": "lat", "required": true, "type": "string", "x-example": "40.7505"}, {"description": "Longitude in decimal degrees", "in": "query", "name": "lon", "required": true, "type": "string", "x-example": "-73.9934"}, {"description": "Market country, default us", "enum": ["us", "ca"], "in": "query", "name": "country", "type": "string"}, {"description": "Maximum events, 1 to 100, default 10", "in": "query", "name": "limit", "type": "integer"}], "path": "/spothero/events/nearby", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "string"}, {"in": "query", "name": "lon", "required": true, "type": "string"}, {"enum": ["us", "ca"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-events-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-events-search", "method": "GET", "params": [{"description": "Free text, e.g. knicks", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "knicks"}, {"description": "Latitude, with lon, to rank by proximity", "in": "query", "name": "lat", "type": "string"}, {"description": "Longitude, with lat", "in": "query", "name": "lon", "type": "string"}, {"description": "Maximum events, 1 to 10", "in": "query", "name": "limit", "type": "integer"}, {"description": "Only events up to this RFC 3339 date-time with seconds and an offset, e.g. 2026-12-31T23:59:59-05:00", "in": "query", "name": "ends", "type": "string"}], "path": "/spothero/events/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "string"}, {"in": "query", "name": "lon", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "ends", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-facilities-lookup": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facilities-lookup", "method": "GET", "params": [{"description": "Comma-separated facility ids, 1 to 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "2488,40510"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Facilities per page, 1 to 100, default 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/facilities/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-facility": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 40510}], "path": "/spothero/facilities/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-facility-details": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-details", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 2488}], "path": "/spothero/facilities/{id}/details", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-facility-monthly": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-monthly", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 2488}, {"description": "Monthly start, ISO-8601 date-time such as 2026-12-01T00:00:00-05:00", "in": "query", "name": "starts", "type": "string"}], "path": "/spothero/facilities/{id}/monthly", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "starts", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-facility-reviews": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-reviews", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 40510}, {"description": "1-based page number, default 1; 10 reviews per page", "in": "query", "name": "page", "type": "integer"}], "path": "/spothero/facilities/{id}/reviews", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-facility-transient": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-transient", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 40510}, {"description": "Parking start, ISO-8601 local date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Parking end, ISO-8601 local date-time", "in": "query", "name": "ends", "type": "string"}, {"description": "Price for an oversize vehicle", "in": "query", "name": "oversize", "type": "boolean"}], "path": "/spothero/facilities/{id}/transient", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "oversize", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "spothero-monthly-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-monthly-search", "method": "GET", "params": [{"description": "Search latitude in decimal degrees", "in": "query", "name": "lat", "required": true, "type": "string", "x-example": "40.7579"}, {"description": "Search longitude in decimal degrees", "in": "query", "name": "lon", "required": true, "type": "string", "x-example": "-73.9722"}, {"description": "Monthly start, ISO-8601 date-time such as 2026-12-01T00:00:00-05:00", "in": "query", "name": "starts", "type": "string"}, {"description": "Results per page, 1 to 200", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Oversize vehicle flag", "enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"description": "Search radius in meters, 1 to 100000", "in": "query", "name": "max_distance_meters", "type": "integer"}, {"description": "Add walking distance and duration", "enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"description": "Also return sold-out facilities", "enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"description": "Sort; only relevance is accepted upstream", "enum": ["relevance"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Cursor: the after value of the previous page's @next link", "in": "query", "name": "after", "type": "string"}], "path": "/spothero/monthly-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "string"}, {"in": "query", "name": "lon", "required": true, "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"in": "query", "name": "max_distance_meters", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"enum": ["relevance"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-performer": {"bodyParam": null, "bodyRequired": false, "id": "spothero-performer", "method": "GET", "params": [{"description": "SpotHero performer id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 287}], "path": "/spothero/performers/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-performers": {"bodyParam": null, "bodyRequired": false, "id": "spothero-performers", "method": "GET", "params": [{"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Performers per page, 1 to 500, default 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/performers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-performers-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-performers-search", "method": "GET", "params": [{"description": "Free text, e.g. taylor", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "taylor"}, {"description": "Maximum performers, 1 to 10", "in": "query", "name": "limit", "type": "integer"}], "path": "/spothero/performers/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-search-params": {"bodyParam": null, "bodyRequired": false, "id": "spothero-search-params", "method": "GET", "params": [{"description": "Free text; required unless lat/lon are given", "in": "query", "name": "query", "type": "string"}, {"description": "Latitude, with lon", "in": "query", "name": "lat", "type": "string"}, {"description": "Longitude, with lat", "in": "query", "name": "lon", "type": "string"}, {"description": "Resolve for a monthly search", "in": "query", "name": "monthly", "type": "boolean"}, {"description": "Window start, ISO-8601 local date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Window end, ISO-8601 local date-time", "in": "query", "name": "ends", "type": "string"}], "path": "/spothero/search-params", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "lat", "type": "string"}, {"in": "query", "name": "lon", "type": "string"}, {"in": "query", "name": "monthly", "type": "boolean"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-transient-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-transient-search", "method": "GET", "params": [{"description": "Search latitude in decimal degrees", "in": "query", "name": "lat", "required": true, "type": "string", "x-example": "40.7579"}, {"description": "Search longitude in decimal degrees", "in": "query", "name": "lon", "required": true, "type": "string", "x-example": "-73.9722"}, {"description": "Parking start, ISO-8601 local date-time such as 2026-12-01T10:00:00", "in": "query", "name": "starts", "type": "string"}, {"description": "Parking end, ISO-8601 local date-time such as 2026-12-01T14:00:00", "in": "query", "name": "ends", "type": "string"}, {"description": "Results per page, 1 to 200", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Price for an oversize vehicle", "enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"description": "Search radius in meters, 1 to 100000", "in": "query", "name": "max_distance_meters", "type": "integer"}, {"description": "Add walking distance and duration", "enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"description": "Also return sold-out facilities", "enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"description": "Cursor: the after value of the previous page's @next link", "in": "query", "name": "after", "type": "string"}, {"description": "Cursor: the overflow_candidates value of the previous page's @next link", "in": "query", "name": "overflow_candidates", "type": "string"}], "path": "/spothero/transient-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "string"}, {"in": "query", "name": "lon", "required": true, "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"in": "query", "name": "max_distance_meters", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "overflow_candidates", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-spothero-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function airport_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-airport-search", $params, $responseType);
    }
    public function airports(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-airports", $params, $responseType);
    }
    public function airport(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-airport", $params, $responseType);
    }
    public function cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-cities", $params, $responseType);
    }
    public function city(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-city", $params, $responseType);
    }
    public function city_destination(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-city-destination", $params, $responseType);
    }
    public function destination_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-destination-categories", $params, $responseType);
    }
    public function destinations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-destinations", $params, $responseType);
    }
    public function destination(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-destination", $params, $responseType);
    }
    public function destination_rates(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-destination-rates", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-events", $params, $responseType);
    }
    public function events_nearby(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-events-nearby", $params, $responseType);
    }
    public function events_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-events-search", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-event", $params, $responseType);
    }
    public function event_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-event-details", $params, $responseType);
    }
    public function facilities_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-facilities-lookup", $params, $responseType);
    }
    public function facility(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-facility", $params, $responseType);
    }
    public function facility_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-facility-details", $params, $responseType);
    }
    public function facility_monthly(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-facility-monthly", $params, $responseType);
    }
    public function facility_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-facility-reviews", $params, $responseType);
    }
    public function facility_transient(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-facility-transient", $params, $responseType);
    }
    public function monthly_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-monthly-search", $params, $responseType);
    }
    public function performers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-performers", $params, $responseType);
    }
    public function performers_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-performers-search", $params, $responseType);
    }
    public function performer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-performer", $params, $responseType);
    }
    public function search_params(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-search-params", $params, $responseType);
    }
    public function transient_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("spothero-transient-search", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
