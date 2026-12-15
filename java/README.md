# Crawlora SpotHero API client for Java

The official Java client for Crawlora's hosted SpotHero API. It exposes 27 endpoints covering parking facilities, airport listings, event parking, and hourly and monthly searches. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-spothero</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-console) to get an API key.

```java
import net.crawlora.spothero.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.airports(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported SpotHero API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-spothero)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-java-api-docs)
