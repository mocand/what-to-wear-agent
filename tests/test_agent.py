import main


def test_agent_configuration():
    assert main.agent.name == "what-to-wear"
    assert main.agent.model == "mistral-large-latest"


def test_instructions_pin_location():
    assert "Lyon, France" in main.INSTRUCTIONS


def test_instructions_require_search_and_forbid_invented_weather():
    assert "web search" in main.INSTRUCTIONS
    assert "Never invent weather data" in main.INSTRUCTIONS


def test_instructions_require_exact_date_and_forecast_basis():
    assert "exact calendar date" in main.INSTRUCTIONS
    assert "forecast it is based on" in main.INSTRUCTIONS
