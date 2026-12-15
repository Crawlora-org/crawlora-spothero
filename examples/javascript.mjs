import { SpotHeroClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SpotHeroClient({ apiKey });

  const airports = await client.airports({  });
  console.log("airports", airports);
  const airport = await client.airport({ iata: "ORD" });
  console.log("airport", airport);
