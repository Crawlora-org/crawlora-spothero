require "json"
require "net/http"
require "uri"

module Crawlora
  module Spothero
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"spothero-airport": {"bodyParam": null, "bodyRequired": false, "id": "spothero-airport", "method": "GET", "params": [{"description": "Three-letter airport code from spothero-airports, e.g. JFK", "in": "path", "name": "iata", "required": true, "type": "string", "x-example": "JFK"}], "path": "/spothero/airports/{iata}", "pathParams": ["iata"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-airport-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-airport-search", "method": "GET", "params": [{"description": "Three-letter airport code from spothero-airports, e.g. JFK", "in": "query", "name": "iata", "required": true, "type": "string", "x-example": "JFK"}, {"description": "Drop-off, ISO-8601 local date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Pick-up, ISO-8601 local date-time", "in": "query", "name": "ends", "type": "string"}, {"description": "Price for an oversize vehicle", "in": "query", "name": "oversize", "type": "boolean"}, {"description": "Results per page, 1 to 200", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Cursor: the after value of the previous page's @next link", "in": "query", "name": "after", "type": "string"}], "path": "/spothero/airport-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "iata", "required": true, "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "oversize", "type": "boolean"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-airports": {"bodyParam": null, "bodyRequired": false, "id": "spothero-airports", "method": "GET", "params": [], "path": "/spothero/airports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-cities": {"bodyParam": null, "bodyRequired": false, "id": "spothero-cities", "method": "GET", "params": [{"description": "Latitude; with lon, sorts by distance", "in": "query", "name": "lat", "type": "string"}, {"description": "Longitude; with lat, sorts by distance", "in": "query", "name": "lon", "type": "string"}, {"description": "Distance order, only with lat/lon", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"description": "Maximum cities, 1 to 500", "in": "query", "name": "limit", "type": "integer"}], "path": "/spothero/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "type": "string"}, {"in": "query", "name": "lon", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-city": {"bodyParam": null, "bodyRequired": false, "id": "spothero-city", "method": "GET", "params": [{"description": "SpotHero city id from spothero-cities", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 15}], "path": "/spothero/cities/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-city-destination": {"bodyParam": null, "bodyRequired": false, "id": "spothero-city-destination", "method": "GET", "params": [{"description": "City slug from spothero-cities, e.g. nyc", "in": "query", "name": "city", "required": true, "type": "string", "x-example": "nyc"}, {"description": "Destination slug, e.g. national-parking", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "national-parking"}], "path": "/spothero/city-destination", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-destination": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destination", "method": "GET", "params": [{"description": "SpotHero destination id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 78615}], "path": "/spothero/destinations/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-destination-categories": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destination-categories", "method": "GET", "params": [], "path": "/spothero/destination-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-destination-rates": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destination-rates", "method": "GET", "params": [{"description": "SpotHero destination id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 78615}], "path": "/spothero/destinations/{id}/rates", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-destinations": {"bodyParam": null, "bodyRequired": false, "id": "spothero-destinations", "method": "GET", "params": [{"description": "City id from spothero-cities", "in": "query", "name": "city_id", "type": "integer"}, {"description": "Category id or slug from spothero-destination-categories", "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "47", "48", "49", "82", "83", "84", "117", "150", "neighborhood", "theaters-and-venues", "landmark", "airport", "hotel", "restaurant", "points-of-interest", "university-parking", "stadium", "festival", "office-buildings", "boroughs", "businesses", "fitness", "condo-buildings", "intersections", "parking-spots", "addresses", "zip-codes", "travel", "cities", "Cruise"], "in": "query", "name": "category", "type": "string"}, {"description": "Case-insensitive title substring", "in": "query", "name": "title", "type": "string"}, {"description": "1-based page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Destinations per page, 1 to 100, default 20", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "47", "48", "49", "82", "83", "84", "117", "150", "neighborhood", "theaters-and-venues", "landmark", "airport", "hotel", "restaurant", "points-of-interest", "university-parking", "stadium", "festival", "office-buildings", "boroughs", "businesses", "fitness", "condo-buildings", "intersections", "parking-spots", "addresses", "zip-codes", "travel", "cities", "Cruise"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "title", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-event": {"bodyParam": null, "bodyRequired": false, "id": "spothero-event", "method": "GET", "params": [{"description": "SpotHero event id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 1435960}], "path": "/spothero/events/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-event-details": {"bodyParam": null, "bodyRequired": false, "id": "spothero-event-details", "method": "GET", "params": [{"description": "SpotHero event id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 1393592}], "path": "/spothero/events/{id}/details", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-events": {"bodyParam": null, "bodyRequired": false, "id": "spothero-events", "method": "GET", "params": [{"description": "SpotHero destination id from spothero-destinations", "in": "query", "name": "destination_id", "type": "integer", "x-example": 745}, {"description": "City slug or id from spothero-cities, e.g. nyc or 15", "in": "query", "name": "city", "type": "string", "x-example": "nyc"}, {"description": "Sort order, default starts; a leading minus reverses it", "enum": ["starts", "-starts", "ends", "-ends", "title", "-title"], "in": "query", "name": "ordering", "type": "string"}, {"description": "Events starting at or after, date or ISO-8601 date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Events starting before, date or ISO-8601 date-time", "in": "query", "name": "ends", "type": "string"}, {"description": "1-based page, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Events per page, 1 to 100, default 20", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "destination_id", "type": "integer"}, {"in": "query", "name": "city", "type": "string"}, {"enum": ["starts", "-starts", "ends", "-ends", "title", "-title"], "in": "query", "name": "ordering", "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-events-nearby": {"bodyParam": null, "bodyRequired": false, "id": "spothero-events-nearby", "method": "GET", "params": [{"description": "Latitude in decimal degrees", "in": "query", "name": "lat", "required": true, "type": "string", "x-example": "40.7505"}, {"description": "Longitude in decimal degrees", "in": "query", "name": "lon", "required": true, "type": "string", "x-example": "-73.9934"}, {"description": "Market country, default us", "enum": ["us", "ca"], "in": "query", "name": "country", "type": "string"}, {"description": "Maximum events, 1 to 100, default 10", "in": "query", "name": "limit", "type": "integer"}], "path": "/spothero/events/nearby", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "string"}, {"in": "query", "name": "lon", "required": true, "type": "string"}, {"enum": ["us", "ca"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-events-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-events-search", "method": "GET", "params": [{"description": "Free text, e.g. knicks", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "knicks"}, {"description": "Latitude, with lon, to rank by proximity", "in": "query", "name": "lat", "type": "string"}, {"description": "Longitude, with lat", "in": "query", "name": "lon", "type": "string"}, {"description": "Maximum events, 1 to 10", "in": "query", "name": "limit", "type": "integer"}, {"description": "Only events up to this RFC 3339 date-time with seconds and an offset, e.g. 2026-12-31T23:59:59-05:00", "in": "query", "name": "ends", "type": "string"}], "path": "/spothero/events/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "string"}, {"in": "query", "name": "lon", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "ends", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-facilities-lookup": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facilities-lookup", "method": "GET", "params": [{"description": "Comma-separated facility ids, 1 to 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "2488,40510"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Facilities per page, 1 to 100, default 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/facilities/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-facility": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 40510}], "path": "/spothero/facilities/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-facility-details": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-details", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 2488}], "path": "/spothero/facilities/{id}/details", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-facility-monthly": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-monthly", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 2488}, {"description": "Monthly start, ISO-8601 date-time such as 2026-12-01T00:00:00-05:00", "in": "query", "name": "starts", "type": "string"}], "path": "/spothero/facilities/{id}/monthly", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "starts", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-facility-reviews": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-reviews", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 40510}, {"description": "1-based page number, default 1; 10 reviews per page", "in": "query", "name": "page", "type": "integer"}], "path": "/spothero/facilities/{id}/reviews", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-facility-transient": {"bodyParam": null, "bodyRequired": false, "id": "spothero-facility-transient", "method": "GET", "params": [{"description": "SpotHero facility id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 40510}, {"description": "Parking start, ISO-8601 local date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Parking end, ISO-8601 local date-time", "in": "query", "name": "ends", "type": "string"}, {"description": "Price for an oversize vehicle", "in": "query", "name": "oversize", "type": "boolean"}], "path": "/spothero/facilities/{id}/transient", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "oversize", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "spothero-monthly-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-monthly-search", "method": "GET", "params": [{"description": "Search latitude in decimal degrees", "in": "query", "name": "lat", "required": true, "type": "string", "x-example": "40.7579"}, {"description": "Search longitude in decimal degrees", "in": "query", "name": "lon", "required": true, "type": "string", "x-example": "-73.9722"}, {"description": "Monthly start, ISO-8601 date-time such as 2026-12-01T00:00:00-05:00", "in": "query", "name": "starts", "type": "string"}, {"description": "Results per page, 1 to 200", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Oversize vehicle flag", "enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"description": "Search radius in meters, 1 to 100000", "in": "query", "name": "max_distance_meters", "type": "integer"}, {"description": "Add walking distance and duration", "enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"description": "Also return sold-out facilities", "enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"description": "Sort; only relevance is accepted upstream", "enum": ["relevance"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Cursor: the after value of the previous page's @next link", "in": "query", "name": "after", "type": "string"}], "path": "/spothero/monthly-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "string"}, {"in": "query", "name": "lon", "required": true, "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"in": "query", "name": "max_distance_meters", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"enum": ["relevance"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-performer": {"bodyParam": null, "bodyRequired": false, "id": "spothero-performer", "method": "GET", "params": [{"description": "SpotHero performer id", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 287}], "path": "/spothero/performers/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "spothero-performers": {"bodyParam": null, "bodyRequired": false, "id": "spothero-performers", "method": "GET", "params": [{"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Performers per page, 1 to 500, default 100", "in": "query", "name": "page_size", "type": "integer"}], "path": "/spothero/performers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-performers-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-performers-search", "method": "GET", "params": [{"description": "Free text, e.g. taylor", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "taylor"}, {"description": "Maximum performers, 1 to 10", "in": "query", "name": "limit", "type": "integer"}], "path": "/spothero/performers/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "spothero-search-params": {"bodyParam": null, "bodyRequired": false, "id": "spothero-search-params", "method": "GET", "params": [{"description": "Free text; required unless lat/lon are given", "in": "query", "name": "query", "type": "string"}, {"description": "Latitude, with lon", "in": "query", "name": "lat", "type": "string"}, {"description": "Longitude, with lat", "in": "query", "name": "lon", "type": "string"}, {"description": "Resolve for a monthly search", "in": "query", "name": "monthly", "type": "boolean"}, {"description": "Window start, ISO-8601 local date-time", "in": "query", "name": "starts", "type": "string"}, {"description": "Window end, ISO-8601 local date-time", "in": "query", "name": "ends", "type": "string"}], "path": "/spothero/search-params", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "lat", "type": "string"}, {"in": "query", "name": "lon", "type": "string"}, {"in": "query", "name": "monthly", "type": "boolean"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}], "security": ["ApiKeyAuth"]}, "spothero-transient-search": {"bodyParam": null, "bodyRequired": false, "id": "spothero-transient-search", "method": "GET", "params": [{"description": "Search latitude in decimal degrees", "in": "query", "name": "lat", "required": true, "type": "string", "x-example": "40.7579"}, {"description": "Search longitude in decimal degrees", "in": "query", "name": "lon", "required": true, "type": "string", "x-example": "-73.9722"}, {"description": "Parking start, ISO-8601 local date-time such as 2026-12-01T10:00:00", "in": "query", "name": "starts", "type": "string"}, {"description": "Parking end, ISO-8601 local date-time such as 2026-12-01T14:00:00", "in": "query", "name": "ends", "type": "string"}, {"description": "Results per page, 1 to 200", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Price for an oversize vehicle", "enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"description": "Search radius in meters, 1 to 100000", "in": "query", "name": "max_distance_meters", "type": "integer"}, {"description": "Add walking distance and duration", "enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"description": "Also return sold-out facilities", "enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"description": "Cursor: the after value of the previous page's @next link", "in": "query", "name": "after", "type": "string"}, {"description": "Cursor: the overflow_candidates value of the previous page's @next link", "in": "query", "name": "overflow_candidates", "type": "string"}], "path": "/spothero/transient-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "string"}, {"in": "query", "name": "lon", "required": true, "type": "string"}, {"in": "query", "name": "starts", "type": "string"}, {"in": "query", "name": "ends", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "oversize", "type": "string"}, {"in": "query", "name": "max_distance_meters", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "include_walking_distance", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "show_unavailable", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "overflow_candidates", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["spothero-airport", "spothero-airport-search", "spothero-airports", "spothero-cities", "spothero-city", "spothero-city-destination", "spothero-destination", "spothero-destination-categories", "spothero-destination-rates", "spothero-destinations", "spothero-event", "spothero-event-details", "spothero-events", "spothero-events-nearby", "spothero-events-search", "spothero-facilities-lookup", "spothero-facility", "spothero-facility-details", "spothero-facility-monthly", "spothero-facility-reviews", "spothero-facility-transient", "spothero-monthly-search", "spothero-performer", "spothero-performers", "spothero-performers-search", "spothero-search-params", "spothero-transient-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-spothero-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('airport_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-airport-search', params, response_type: response_type)
      end
      define_method('airports') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-airports', params, response_type: response_type)
      end
      define_method('airport') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-airport', params, response_type: response_type)
      end
      define_method('cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-cities', params, response_type: response_type)
      end
      define_method('city') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-city', params, response_type: response_type)
      end
      define_method('city_destination') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-city-destination', params, response_type: response_type)
      end
      define_method('destination_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-destination-categories', params, response_type: response_type)
      end
      define_method('destinations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-destinations', params, response_type: response_type)
      end
      define_method('destination') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-destination', params, response_type: response_type)
      end
      define_method('destination_rates') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-destination-rates', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-events', params, response_type: response_type)
      end
      define_method('events_nearby') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-events-nearby', params, response_type: response_type)
      end
      define_method('events_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-events-search', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-event', params, response_type: response_type)
      end
      define_method('event_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-event-details', params, response_type: response_type)
      end
      define_method('facilities_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-facilities-lookup', params, response_type: response_type)
      end
      define_method('facility') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-facility', params, response_type: response_type)
      end
      define_method('facility_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-facility-details', params, response_type: response_type)
      end
      define_method('facility_monthly') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-facility-monthly', params, response_type: response_type)
      end
      define_method('facility_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-facility-reviews', params, response_type: response_type)
      end
      define_method('facility_transient') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-facility-transient', params, response_type: response_type)
      end
      define_method('monthly_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-monthly-search', params, response_type: response_type)
      end
      define_method('performers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-performers', params, response_type: response_type)
      end
      define_method('performers_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-performers-search', params, response_type: response_type)
      end
      define_method('performer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-performer', params, response_type: response_type)
      end
      define_method('search_params') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-search-params', params, response_type: response_type)
      end
      define_method('transient_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('spothero-transient-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
