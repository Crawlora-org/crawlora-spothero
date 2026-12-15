# SpotHero API endpoint reference and client usage

This reference lists all 27 public SpotHero API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/spothero`, `crawlora-spothero`, and `crawlora-spothero` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape SpotHero locally; Crawlora is independent from and not endorsed by SpotHero or its owners.

The package tracks the public API contract revision `sha256:34c906dec2a78e170af9f132a8eabe37443bbc0a3e716af3c116aaaf042e4e6e` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `spothero`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `airport` | `airport` | `spothero.airport` | `GET /spothero/airports/{iata}` | `iata` (path, required) | SpotHero airport detail |
| `airports` | `airports` | `spothero.airports` | `GET /spothero/airports` | — | List SpotHero airports |
| `airportSearch` | `airport_search` | `spothero.airport_search` | `GET /spothero/airport-search` | `iata` (query, required), `starts` (query, optional), `ends` (query, optional), `oversize` (query, optional), `page_size` (query, optional), `after` (query, optional) | Search SpotHero airport parking with prices |
| `cities` | `cities` | `spothero.cities` | `GET /spothero/cities` | `lat` (query, optional), `lon` (query, optional), `order` (query, optional; values: `asc`, `desc`), `limit` (query, optional) | List SpotHero cities |
| `city` | `city` | `spothero.city` | `GET /spothero/cities/{id}` | `id` (path, required) | SpotHero city detail and destination categories |
| `cityDestination` | `city_destination` | `spothero.city_destination` | `GET /spothero/city-destination` | `city` (query, required), `slug` (query, required) | SpotHero destination by URL slugs |
| `destination` | `destination` | `spothero.destination` | `GET /spothero/destinations/{id}` | `id` (path, required) | SpotHero destination detail |
| `destinationCategories` | `destination_categories` | `spothero.destination_categories` | `GET /spothero/destination-categories` | — | List SpotHero destination categories |
| `destinationRates` | `destination_rates` | `spothero.destination_rates` | `GET /spothero/destinations/{id}/rates` | `id` (path, required) | SpotHero destination average parking prices |
| `destinations` | `destinations` | `spothero.destinations` | `GET /spothero/destinations` | `city_id` (query, optional), `category` (query, optional; values: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `47`, `48`, `49`, `82`, `83`, `84`, `117`, `150`, `neighborhood`, `theaters-and-venues`, `landmark`, `airport`, `hotel`, `restaurant`, `points-of-interest`, `university-parking`, `stadium`, `festival`, `office-buildings`, `boroughs`, `businesses`, `fitness`, `condo-buildings`, `intersections`, `parking-spots`, `addresses`, `zip-codes`, `travel`, `cities`, `Cruise`), `title` (query, optional), `page` (query, optional), `page_size` (query, optional) | List SpotHero destinations |
| `event` | `event` | `spothero.event` | `GET /spothero/events/{id}` | `id` (path, required) | SpotHero event detail |
| `eventDetails` | `event_details` | `spothero.event_details` | `GET /spothero/events/{id}/details` | `id` (path, required) | SpotHero event types and popularity |
| `events` | `events` | `spothero.events` | `GET /spothero/events` | `destination_id` (query, optional), `city` (query, optional), `ordering` (query, optional; values: `starts`, `-starts`, `ends`, `-ends`, `title`, `-title`), `starts` (query, optional), `ends` (query, optional), `page` (query, optional), `page_size` (query, optional) | List SpotHero events |
| `eventsNearby` | `events_nearby` | `spothero.events_nearby` | `GET /spothero/events/nearby` | `lat` (query, required), `lon` (query, required), `country` (query, optional; values: `us`, `ca`), `limit` (query, optional) | List upcoming SpotHero events near a point |
| `eventsSearch` | `events_search` | `spothero.events_search` | `GET /spothero/events/search` | `query` (query, required), `lat` (query, optional), `lon` (query, optional), `limit` (query, optional), `ends` (query, optional) | Search SpotHero events |
| `facilitiesLookup` | `facilities_lookup` | `spothero.facilities_lookup` | `GET /spothero/facilities/lookup` | `ids` (query, required), `page` (query, optional), `page_size` (query, optional) | Look up many SpotHero facilities by id |
| `facility` | `facility` | `spothero.facility` | `GET /spothero/facilities/{id}` | `id` (path, required) | SpotHero facility detail |
| `facilityDetails` | `facility_details` | `spothero.facility_details` | `GET /spothero/facilities/{id}/details` | `id` (path, required) | SpotHero facility policies and redemption instructions |
| `facilityMonthly` | `facility_monthly` | `spothero.facility_monthly` | `GET /spothero/facilities/{id}/monthly` | `id` (path, required), `starts` (query, optional) | SpotHero facility monthly availability and prices |
| `facilityReviews` | `facility_reviews` | `spothero.facility_reviews` | `GET /spothero/facilities/{id}/reviews` | `id` (path, required), `page` (query, optional) | SpotHero facility customer reviews |
| `facilityTransient` | `facility_transient` | `spothero.facility_transient` | `GET /spothero/facilities/{id}/transient` | `id` (path, required), `starts` (query, optional), `ends` (query, optional), `oversize` (query, optional) | SpotHero facility hourly/daily availability and price |
| `monthlySearch` | `monthly_search` | `spothero.monthly_search` | `GET /spothero/monthly-search` | `lat` (query, required), `lon` (query, required), `starts` (query, optional), `page_size` (query, optional), `oversize` (query, optional; values: `true`, `false`), `max_distance_meters` (query, optional), `include_walking_distance` (query, optional; values: `true`, `false`), `show_unavailable` (query, optional; values: `true`, `false`), `sort_by` (query, optional; values: `relevance`), `after` (query, optional) | Search SpotHero monthly parking with prices |
| `performer` | `performer` | `spothero.performer` | `GET /spothero/performers/{id}` | `id` (path, required) | SpotHero performer by id |
| `performers` | `performers` | `spothero.performers` | `GET /spothero/performers` | `page` (query, optional), `page_size` (query, optional) | List SpotHero performers |
| `performersSearch` | `performers_search` | `spothero.performers_search` | `GET /spothero/performers/search` | `query` (query, required), `limit` (query, optional) | Search SpotHero performers |
| `searchParams` | `search_params` | `spothero.search_params` | `GET /spothero/search-params` | `query` (query, optional), `lat` (query, optional), `lon` (query, optional), `monthly` (query, optional), `starts` (query, optional), `ends` (query, optional) | Resolve a SpotHero search |
| `transientSearch` | `transient_search` | `spothero.transient_search` | `GET /spothero/transient-search` | `lat` (query, required), `lon` (query, required), `starts` (query, optional), `ends` (query, optional), `page_size` (query, optional), `oversize` (query, optional; values: `true`, `false`), `max_distance_meters` (query, optional), `include_walking_distance` (query, optional; values: `true`, `false`), `show_unavailable` (query, optional; values: `true`, `false`), `after` (query, optional), `overflow_candidates` (query, optional) | Search SpotHero hourly/daily parking with prices |

## Client forms

- JavaScript: import `SpotHeroClient` (also exported as `Client`) from `@crawlora-org/spothero`; use `new SpotHeroClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SpotHeroClient` (also exported as `Client`) from `crawlora_spothero`; use `with SpotHeroClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSpotHeroClient`, used with `async with` and `await`.
- Rust: add `crawlora-spothero` with Cargo; import `Client` and the generated operation parameter struct, then call `client.spothero.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-spothero/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
