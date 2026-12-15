# @crawlora-org/spothero — SpotHero API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted SpotHero API.
It exposes 27 API endpoints for parking facilities, airport listings, event parking, and hourly and monthly searches through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-homepage). It does not run a browser or scrape SpotHero locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by SpotHero or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-pricing)

## Install

```sh
npm install @crawlora-org/spothero
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SpotHeroClient } from "@crawlora-org/spothero";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SpotHeroClient({ apiKey });
const result1 = await client.airports({});
console.log(result1);
const result2 = await client.airport({ iata: "ORD" });
console.log(result2);
```

The client also exports `Client` as an alias for `SpotHeroClient`. Operation
methods are available directly in camelCase and through the `spothero`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-spothero/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported SpotHero API endpoints

This package exposes each route below as a direct method and through the `spothero` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-spothero/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
