import requests
from ollama import chat

# model_to_use = "mistral:latest"
# model_to_use = "mistral-nemo:12b"
# model_to_use = "gpt-oss:20b"
model_to_use = "llama3.1:8b"
# model_to_use = "qwen3:14b"
# model_to_use = "qwen3:4b"
# model_to_use = "qwen3:8b"
# model_to_use = "llama3.2:3b"
# model_to_use = "llama3.3:latest"

def get_temperature(city: str) -> str:
  """Get the current temperature for a city

  Args:
    city: The name of the city

  Returns:
    The current temperature for the city
  """
  temperatures = {
    "New York": "22°C",
    "London": "15°C",
    "Tokyo": "18°C",
  }
  return temperatures.get(city, "Unknown")

def get_temperature_nws(city: str) -> str:
    """Get the current temp at NWS by calling the API
    https://api.weather.gov/gridpoints/XXX/14,17/forecast
    """
    return(requests.get('https://api.weather.gov/gridpoints/XXX/14,17/forecast').json())

messages = [{"role": "user", "content": "What's the temperature in Kansas City?"}]

# pass functions directly as tools in the tools list or as a JSON schema
response = chat(model=model_to_use, messages=messages, tools=[get_temperature_nws], think=False)
message = str(response.message)

messages.append({"role": "assistant", "content": message})
if response.message.tool_calls:
  # only recommended for models which only return a single tool call
  call = response.message.tool_calls[0]
  result = get_temperature_nws(**call.function.arguments)
  # add the tool result to the messages
  messages.append({"role": "tool", "tool_name": call.function.name, "content": str(result)})

  final_response = chat(model=model_to_use, messages=messages, tools=[get_temperature_nws], think=False)
  print(final_response.message.content)
