# What to Wear Agent

A Mistral Studio agent that tells you what to wear. Ask it "what should I wear tomorrow?" and it
looks up the weather forecast for Lyon, France with its built-in web search connector, then
recommends an outfit based on temperature, precipitation, and wind.

## Usage

Run locally:

```bash
uv run python main.py
```

Chat with it locally or after deployment:

```bash
mistral agents chat          # local process
mistral agents chat what-to-wear  # deployed agent
```

Deploy to Mistral-managed hosting from a pushed commit:

```bash
mistral agents deploy
```

## Tests

```bash
uv run pytest
```
