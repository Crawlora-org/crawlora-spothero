package net.crawlora.spothero;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the SpotHero endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 27;
    public static final List<String> OPERATION_IDS = List.of(
            "spothero-airport",
            "spothero-airport-search",
            "spothero-airports",
            "spothero-cities",
            "spothero-city",
            "spothero-city-destination",
            "spothero-destination",
            "spothero-destination-categories",
            "spothero-destination-rates",
            "spothero-destinations",
            "spothero-event",
            "spothero-event-details",
            "spothero-events",
            "spothero-events-nearby",
            "spothero-events-search",
            "spothero-facilities-lookup",
            "spothero-facility",
            "spothero-facility-details",
            "spothero-facility-monthly",
            "spothero-facility-reviews",
            "spothero-facility-transient",
            "spothero-monthly-search",
            "spothero-performer",
            "spothero-performers",
            "spothero-performers-search",
            "spothero-search-params",
            "spothero-transient-search"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("spothero-airport-search", new Operation("spothero-airport-search", "GET", "/spothero/airport-search", Map.ofEntries(Map.entry("iata", new Param("iata", "query", true, "string", List.of(), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv")), Map.entry("ends", new Param("ends", "query", false, "string", List.of(), "csv")), Map.entry("oversize", new Param("oversize", "query", false, "boolean", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-airports", new Operation("spothero-airports", "GET", "/spothero/airports", Map.of(), List.of("application/json")));
        operations.put("spothero-airport", new Operation("spothero-airport", "GET", "/spothero/airports/{iata}", Map.ofEntries(Map.entry("iata", new Param("iata", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-cities", new Operation("spothero-cities", "GET", "/spothero/cities", Map.ofEntries(Map.entry("lat", new Param("lat", "query", false, "string", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "string", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-city", new Operation("spothero-city", "GET", "/spothero/cities/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-city-destination", new Operation("spothero-city-destination", "GET", "/spothero/city-destination", Map.ofEntries(Map.entry("city", new Param("city", "query", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-destination-categories", new Operation("spothero-destination-categories", "GET", "/spothero/destination-categories", Map.of(), List.of("application/json")));
        operations.put("spothero-destinations", new Operation("spothero-destinations", "GET", "/spothero/destinations", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "47", "48", "49", "82", "83", "84", "117", "150", "neighborhood", "theaters-and-venues", "landmark", "airport", "hotel", "restaurant", "points-of-interest", "university-parking", "stadium", "festival", "office-buildings", "boroughs", "businesses", "fitness", "condo-buildings", "intersections", "parking-spots", "addresses", "zip-codes", "travel", "cities", "Cruise"), "csv")), Map.entry("title", new Param("title", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-destination", new Operation("spothero-destination", "GET", "/spothero/destinations/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-destination-rates", new Operation("spothero-destination-rates", "GET", "/spothero/destinations/{id}/rates", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-events", new Operation("spothero-events", "GET", "/spothero/events", Map.ofEntries(Map.entry("destination_id", new Param("destination_id", "query", false, "integer", List.of(), "csv")), Map.entry("city", new Param("city", "query", false, "string", List.of(), "csv")), Map.entry("ordering", new Param("ordering", "query", false, "string", List.of("starts", "-starts", "ends", "-ends", "title", "-title"), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv")), Map.entry("ends", new Param("ends", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-events-nearby", new Operation("spothero-events-nearby", "GET", "/spothero/events/nearby", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "string", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("us", "ca"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-events-search", new Operation("spothero-events-search", "GET", "/spothero/events/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", false, "string", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("ends", new Param("ends", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-event", new Operation("spothero-event", "GET", "/spothero/events/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-event-details", new Operation("spothero-event-details", "GET", "/spothero/events/{id}/details", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-facilities-lookup", new Operation("spothero-facilities-lookup", "GET", "/spothero/facilities/lookup", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-facility", new Operation("spothero-facility", "GET", "/spothero/facilities/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-facility-details", new Operation("spothero-facility-details", "GET", "/spothero/facilities/{id}/details", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-facility-monthly", new Operation("spothero-facility-monthly", "GET", "/spothero/facilities/{id}/monthly", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-facility-reviews", new Operation("spothero-facility-reviews", "GET", "/spothero/facilities/{id}/reviews", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-facility-transient", new Operation("spothero-facility-transient", "GET", "/spothero/facilities/{id}/transient", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv")), Map.entry("ends", new Param("ends", "query", false, "string", List.of(), "csv")), Map.entry("oversize", new Param("oversize", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-monthly-search", new Operation("spothero-monthly-search", "GET", "/spothero/monthly-search", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "string", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "string", List.of(), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("oversize", new Param("oversize", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("max_distance_meters", new Param("max_distance_meters", "query", false, "integer", List.of(), "csv")), Map.entry("include_walking_distance", new Param("include_walking_distance", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("show_unavailable", new Param("show_unavailable", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("relevance"), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-performers", new Operation("spothero-performers", "GET", "/spothero/performers", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-performers-search", new Operation("spothero-performers-search", "GET", "/spothero/performers/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-performer", new Operation("spothero-performer", "GET", "/spothero/performers/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-search-params", new Operation("spothero-search-params", "GET", "/spothero/search-params", Map.ofEntries(Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", false, "string", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "string", List.of(), "csv")), Map.entry("monthly", new Param("monthly", "query", false, "boolean", List.of(), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv")), Map.entry("ends", new Param("ends", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("spothero-transient-search", new Operation("spothero-transient-search", "GET", "/spothero/transient-search", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "string", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "string", List.of(), "csv")), Map.entry("starts", new Param("starts", "query", false, "string", List.of(), "csv")), Map.entry("ends", new Param("ends", "query", false, "string", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("oversize", new Param("oversize", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("max_distance_meters", new Param("max_distance_meters", "query", false, "integer", List.of(), "csv")), Map.entry("include_walking_distance", new Param("include_walking_distance", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("show_unavailable", new Param("show_unavailable", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv")), Map.entry("overflow_candidates", new Param("overflow_candidates", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown SpotHero operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object airportSearch(Map<String, ?> params) { return request("spothero-airport-search", params); }
    public Object airports(Map<String, ?> params) { return request("spothero-airports", params); }
    public Object airport(Map<String, ?> params) { return request("spothero-airport", params); }
    public Object cities(Map<String, ?> params) { return request("spothero-cities", params); }
    public Object city(Map<String, ?> params) { return request("spothero-city", params); }
    public Object cityDestination(Map<String, ?> params) { return request("spothero-city-destination", params); }
    public Object destinationCategories(Map<String, ?> params) { return request("spothero-destination-categories", params); }
    public Object destinations(Map<String, ?> params) { return request("spothero-destinations", params); }
    public Object destination(Map<String, ?> params) { return request("spothero-destination", params); }
    public Object destinationRates(Map<String, ?> params) { return request("spothero-destination-rates", params); }
    public Object events(Map<String, ?> params) { return request("spothero-events", params); }
    public Object eventsNearby(Map<String, ?> params) { return request("spothero-events-nearby", params); }
    public Object eventsSearch(Map<String, ?> params) { return request("spothero-events-search", params); }
    public Object event(Map<String, ?> params) { return request("spothero-event", params); }
    public Object eventDetails(Map<String, ?> params) { return request("spothero-event-details", params); }
    public Object facilitiesLookup(Map<String, ?> params) { return request("spothero-facilities-lookup", params); }
    public Object facility(Map<String, ?> params) { return request("spothero-facility", params); }
    public Object facilityDetails(Map<String, ?> params) { return request("spothero-facility-details", params); }
    public Object facilityMonthly(Map<String, ?> params) { return request("spothero-facility-monthly", params); }
    public Object facilityReviews(Map<String, ?> params) { return request("spothero-facility-reviews", params); }
    public Object facilityTransient(Map<String, ?> params) { return request("spothero-facility-transient", params); }
    public Object monthlySearch(Map<String, ?> params) { return request("spothero-monthly-search", params); }
    public Object performers(Map<String, ?> params) { return request("spothero-performers", params); }
    public Object performersSearch(Map<String, ?> params) { return request("spothero-performers-search", params); }
    public Object performer(Map<String, ?> params) { return request("spothero-performer", params); }
    public Object searchParams(Map<String, ?> params) { return request("spothero-search-params", params); }
    public Object transientSearch(Map<String, ?> params) { return request("spothero-transient-search", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
