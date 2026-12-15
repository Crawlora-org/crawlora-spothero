# Crawlora SpotHero API client for PHP (`crawlora/spothero`)

This PHP package calls Crawlora's hosted SpotHero API at `https://api.crawlora.net/api/v1`. It exposes 27 endpoints covering parking facilities, airport listings, event parking, and hourly and monthly searches. It does not call or scrape SpotHero directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-pricing)

## Install

```sh
composer require crawlora/spothero
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Spothero\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("spothero-airports", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 27 API operations.

## Supported SpotHero API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-spothero). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md).
