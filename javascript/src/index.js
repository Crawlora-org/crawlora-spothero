import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SpotHeroClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-spothero-js/0.1.0" });
    this["airportSearch"] = (...args) => this.request("spothero-airport-search", ...args);
    this["airports"] = (...args) => this.request("spothero-airports", ...args);
    this["airport"] = (...args) => this.request("spothero-airport", ...args);
    this["cities"] = (...args) => this.request("spothero-cities", ...args);
    this["city"] = (...args) => this.request("spothero-city", ...args);
    this["cityDestination"] = (...args) => this.request("spothero-city-destination", ...args);
    this["destinationCategories"] = (...args) => this.request("spothero-destination-categories", ...args);
    this["destinations"] = (...args) => this.request("spothero-destinations", ...args);
    this["destination"] = (...args) => this.request("spothero-destination", ...args);
    this["destinationRates"] = (...args) => this.request("spothero-destination-rates", ...args);
    this["events"] = (...args) => this.request("spothero-events", ...args);
    this["eventsNearby"] = (...args) => this.request("spothero-events-nearby", ...args);
    this["eventsSearch"] = (...args) => this.request("spothero-events-search", ...args);
    this["event"] = (...args) => this.request("spothero-event", ...args);
    this["eventDetails"] = (...args) => this.request("spothero-event-details", ...args);
    this["facilitiesLookup"] = (...args) => this.request("spothero-facilities-lookup", ...args);
    this["facility"] = (...args) => this.request("spothero-facility", ...args);
    this["facilityDetails"] = (...args) => this.request("spothero-facility-details", ...args);
    this["facilityMonthly"] = (...args) => this.request("spothero-facility-monthly", ...args);
    this["facilityReviews"] = (...args) => this.request("spothero-facility-reviews", ...args);
    this["facilityTransient"] = (...args) => this.request("spothero-facility-transient", ...args);
    this["monthlySearch"] = (...args) => this.request("spothero-monthly-search", ...args);
    this["performers"] = (...args) => this.request("spothero-performers", ...args);
    this["performersSearch"] = (...args) => this.request("spothero-performers-search", ...args);
    this["performer"] = (...args) => this.request("spothero-performer", ...args);
    this["searchParams"] = (...args) => this.request("spothero-search-params", ...args);
    this["transientSearch"] = (...args) => this.request("spothero-transient-search", ...args);
  }
}

export { SpotHeroClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SpotHeroClient;
