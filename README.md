# SpotHero clients for Crawlora

Official Crawlora client packages for the hosted SpotHero API. Access 27 API endpoints covering parking facilities, airport listings, event parking, and hourly and monthly searches from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape SpotHero locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by SpotHero or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/spothero`](javascript/README.md)
- Python: [`crawlora-spothero`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-spothero`](go.mod)
- Ruby: [`crawlora-spothero`](ruby/README.md)
- Java: [`net.crawlora:crawlora-spothero:0.1.0`](java/README.md)
- PHP: [`crawlora/spothero`](php/README.md)
- Rust: [`crawlora-spothero`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 27 selected public SpotHero API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
