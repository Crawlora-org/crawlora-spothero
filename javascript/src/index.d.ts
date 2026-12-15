import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SpotHeroClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportSearch(params: OperationParamsMap["spothero-airport-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airports(params?: OperationParamsMap["spothero-airports"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airport(params: OperationParamsMap["spothero-airport"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cities(params?: OperationParamsMap["spothero-cities"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  city(params: OperationParamsMap["spothero-city"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cityDestination(params: OperationParamsMap["spothero-city-destination"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  destinationCategories(params?: OperationParamsMap["spothero-destination-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  destinations(params?: OperationParamsMap["spothero-destinations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  destination(params: OperationParamsMap["spothero-destination"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  destinationRates(params: OperationParamsMap["spothero-destination-rates"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params?: OperationParamsMap["spothero-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventsNearby(params: OperationParamsMap["spothero-events-nearby"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventsSearch(params: OperationParamsMap["spothero-events-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["spothero-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventDetails(params: OperationParamsMap["spothero-event-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facilitiesLookup(params: OperationParamsMap["spothero-facilities-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facility(params: OperationParamsMap["spothero-facility"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facilityDetails(params: OperationParamsMap["spothero-facility-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facilityMonthly(params: OperationParamsMap["spothero-facility-monthly"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facilityReviews(params: OperationParamsMap["spothero-facility-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facilityTransient(params: OperationParamsMap["spothero-facility-transient"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  monthlySearch(params: OperationParamsMap["spothero-monthly-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  performers(params?: OperationParamsMap["spothero-performers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  performersSearch(params: OperationParamsMap["spothero-performers-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  performer(params: OperationParamsMap["spothero-performer"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchParams(params?: OperationParamsMap["spothero-search-params"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transientSearch(params: OperationParamsMap["spothero-transient-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportSearch(params: OperationParamsMap["spothero-airport-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airports(params?: OperationParamsMap["spothero-airports"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airport(params: OperationParamsMap["spothero-airport"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cities(params?: OperationParamsMap["spothero-cities"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  city(params: OperationParamsMap["spothero-city"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cityDestination(params: OperationParamsMap["spothero-city-destination"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  destinationCategories(params?: OperationParamsMap["spothero-destination-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  destinations(params?: OperationParamsMap["spothero-destinations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  destination(params: OperationParamsMap["spothero-destination"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  destinationRates(params: OperationParamsMap["spothero-destination-rates"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params?: OperationParamsMap["spothero-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventsNearby(params: OperationParamsMap["spothero-events-nearby"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventsSearch(params: OperationParamsMap["spothero-events-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["spothero-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventDetails(params: OperationParamsMap["spothero-event-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facilitiesLookup(params: OperationParamsMap["spothero-facilities-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facility(params: OperationParamsMap["spothero-facility"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facilityDetails(params: OperationParamsMap["spothero-facility-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facilityMonthly(params: OperationParamsMap["spothero-facility-monthly"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facilityReviews(params: OperationParamsMap["spothero-facility-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facilityTransient(params: OperationParamsMap["spothero-facility-transient"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  monthlySearch(params: OperationParamsMap["spothero-monthly-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  performers(params?: OperationParamsMap["spothero-performers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  performersSearch(params: OperationParamsMap["spothero-performers-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  performer(params: OperationParamsMap["spothero-performer"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchParams(params?: OperationParamsMap["spothero-search-params"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transientSearch(params: OperationParamsMap["spothero-transient-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  airportSearch(...args: OperationRequestArgs<"spothero-airport-search">): Promise<OperationResponseMap["spothero-airport-search"]>;
  airports(...args: OperationRequestArgs<"spothero-airports">): Promise<OperationResponseMap["spothero-airports"]>;
  airport(...args: OperationRequestArgs<"spothero-airport">): Promise<OperationResponseMap["spothero-airport"]>;
  cities(...args: OperationRequestArgs<"spothero-cities">): Promise<OperationResponseMap["spothero-cities"]>;
  city(...args: OperationRequestArgs<"spothero-city">): Promise<OperationResponseMap["spothero-city"]>;
  cityDestination(...args: OperationRequestArgs<"spothero-city-destination">): Promise<OperationResponseMap["spothero-city-destination"]>;
  destinationCategories(...args: OperationRequestArgs<"spothero-destination-categories">): Promise<OperationResponseMap["spothero-destination-categories"]>;
  destinations(...args: OperationRequestArgs<"spothero-destinations">): Promise<OperationResponseMap["spothero-destinations"]>;
  destination(...args: OperationRequestArgs<"spothero-destination">): Promise<OperationResponseMap["spothero-destination"]>;
  destinationRates(...args: OperationRequestArgs<"spothero-destination-rates">): Promise<OperationResponseMap["spothero-destination-rates"]>;
  events(...args: OperationRequestArgs<"spothero-events">): Promise<OperationResponseMap["spothero-events"]>;
  eventsNearby(...args: OperationRequestArgs<"spothero-events-nearby">): Promise<OperationResponseMap["spothero-events-nearby"]>;
  eventsSearch(...args: OperationRequestArgs<"spothero-events-search">): Promise<OperationResponseMap["spothero-events-search"]>;
  event(...args: OperationRequestArgs<"spothero-event">): Promise<OperationResponseMap["spothero-event"]>;
  eventDetails(...args: OperationRequestArgs<"spothero-event-details">): Promise<OperationResponseMap["spothero-event-details"]>;
  facilitiesLookup(...args: OperationRequestArgs<"spothero-facilities-lookup">): Promise<OperationResponseMap["spothero-facilities-lookup"]>;
  facility(...args: OperationRequestArgs<"spothero-facility">): Promise<OperationResponseMap["spothero-facility"]>;
  facilityDetails(...args: OperationRequestArgs<"spothero-facility-details">): Promise<OperationResponseMap["spothero-facility-details"]>;
  facilityMonthly(...args: OperationRequestArgs<"spothero-facility-monthly">): Promise<OperationResponseMap["spothero-facility-monthly"]>;
  facilityReviews(...args: OperationRequestArgs<"spothero-facility-reviews">): Promise<OperationResponseMap["spothero-facility-reviews"]>;
  facilityTransient(...args: OperationRequestArgs<"spothero-facility-transient">): Promise<OperationResponseMap["spothero-facility-transient"]>;
  monthlySearch(...args: OperationRequestArgs<"spothero-monthly-search">): Promise<OperationResponseMap["spothero-monthly-search"]>;
  performers(...args: OperationRequestArgs<"spothero-performers">): Promise<OperationResponseMap["spothero-performers"]>;
  performersSearch(...args: OperationRequestArgs<"spothero-performers-search">): Promise<OperationResponseMap["spothero-performers-search"]>;
  performer(...args: OperationRequestArgs<"spothero-performer">): Promise<OperationResponseMap["spothero-performer"]>;
  searchParams(...args: OperationRequestArgs<"spothero-search-params">): Promise<OperationResponseMap["spothero-search-params"]>;
  transientSearch(...args: OperationRequestArgs<"spothero-transient-search">): Promise<OperationResponseMap["spothero-transient-search"]>;
}
export { SpotHeroClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SpotHeroClient;
