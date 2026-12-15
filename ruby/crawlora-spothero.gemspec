require_relative "lib/crawlora/spothero/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-spothero"
  spec.version = Crawlora::Spothero::VERSION
  spec.summary = "SpotHero API client for Crawlora (27 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted SpotHero API. Access parking facilities, airport listings, event parking, and hourly and monthly searches. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=spothero-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-spothero", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-spothero/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
