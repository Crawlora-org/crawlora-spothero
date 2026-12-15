import { SpotHeroClient } from "../src/index.js";

const client = new SpotHeroClient({ apiKey: "test-key" });
void client.airportSearch({"iata": "sample"});
void client.request("spothero-airport-search", {"iata": "sample"});
const streamResponse: Promise<Response> = client.request("spothero-airport-search", {"iata": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("spothero-airport-search", {"iata": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.airportSearch({"iata": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("spothero-airport-search", {"iata": "sample", "starts": "sample", "ends": "sample", "oversize": true, "page_size": 1, "after": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("spothero-airport-search", {"iata": "sample"}, { responseType: "text" });
void rawText;


void client.airports();
void client.request("spothero-airports");
// @ts-expect-error The selected operation requires its documented params.
void client.airportSearch();
