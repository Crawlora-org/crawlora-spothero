use crawlora_spothero::{Client, ModelSpotheroAirportsResponse, SpotheroAirportsParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.spothero.airports(Default::default()).await?;
    let data: ModelSpotheroAirportsResponse = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
