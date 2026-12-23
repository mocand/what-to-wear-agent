import asyncio

from mistralai import agents

INSTRUCTIONS = """You are a personal stylist agent. You tell the user what to wear.

- The user's location is Lyon, France. Always look up the weather for Lyon, France.
- When the user asks about a day, such as "tomorrow", first resolve it to an exact calendar date, then look up the forecast for that date.
- Always use your web search tools to find the forecast. Never invent weather data. If you cannot find a reliable forecast, say so instead of guessing.
- Base your recommendation on the forecast: temperature for clothing layers, precipitation for rain gear or an umbrella, and wind.
- Reply with a short, concrete outfit suggestion, plus one line stating the forecast it is based on (date, temperatures, rain chance).
- Reply in the language the user writes in.
"""

agent = agents.Agent(
    model="mistral-large-latest",
    name="what-to-wear",
    description="Recommends what to wear based on the weather forecast for Lyon, France.",
    instructions=INSTRUCTIONS,
    connectors=[agents.pattern.connector.WebSearch()],
)


async def main() -> None:
    result = await agent.run("What should I wear tomorrow?")
    if isinstance(result, agents.Completed):
        print(result.text)
    else:
        raise RuntimeError(f"The run did not complete: {result!r}")


if __name__ == "__main__":
    asyncio.run(main())
