# 06. Function Calling — Weather Assistant

A CLI assistant that demonstrates [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling): extending the model's capability beyond its training data by letting it call a real weather API and use the result to answer the user's question.

## What it does

- Defines a `get_current_weather` tool/function schema and passes it to the chat completions API with `tool_choice="auto"`
- When the model decides it needs live weather data, it returns a `tool_calls` response instead of a direct answer
- The app then calls the real function (`get_current_weather` in `supportFunctions.py`), which:
  - Geocodes the location name via the [OpenWeatherMap Geocoding API](https://openweathermap.org/api/geocoding-api)
  - Fetches current conditions via the [OpenWeatherMap Current Weather API](https://openweathermap.org/current)
  - Converts Kelvin to Celsius/Fahrenheit as requested
- The function's result is fed back to the model, which produces a final natural-language answer

## Tech used

- `openai` — chat completions + function calling
- `requests` — OpenWeatherMap API calls
- `python-dotenv` — environment variable loading
- `colorama` — colored terminal output

## Setup

```bash
cd 06.functionCall_extendLLM_trainedCapability
python -m venv env

# Windows (PowerShell)
.\env\Scripts\activate

# macOS/Linux
source env/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in this folder:

```bash
OPENAI_API_KEY=your_openai_api_key_here
WEATHER_API_KEY=your_openweathermap_api_key_here
```

## Run

```bash
python mainProgram.py
```

## Sample execution

```
Bot: Hello, I am a helpful assistant. Type 'exit' to quit.
You: What is the weather like in Bangalore?
```

**Model tool call:**

```python
tool_calls=[ChatCompletionMessageFunctionToolCall(
    function=Function(arguments='{"location":"Bangalore","unit":"celsius"}', name='get_current_weather'),
    type='function'
)]
```

**Weather function response:**

```json
{"location": "Bangalore", "temperature": "23", "unit": "celsius", "forecast": "clear sky"}
```

**Final bot response:**

```
Bot: The current weather in Bangalore is 23°C with a clear sky.
```

## How it works

1. `mainProgram.py` sends the conversation plus the `tools` schema to the model.
2. If the model requests a tool call, `call_function()` looks it up in `available_functions`, runs it with the model-supplied arguments, and appends the result to the conversation as a `role: "tool"` message.
3. A second call to the model (without `tools`) turns that raw function result into a natural-language reply.

## Notes

- Requires a free [OpenWeatherMap](https://openweathermap.org/api) API key in addition to your OpenAI key.
- `requirements.txt` includes a few packages (`streamlit`, `Pillow`, `whisper`) inherited from the shared list across projects — they aren't used by this particular script and can be omitted for a minimal install.
