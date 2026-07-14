import requests
import json

response = requests.post(
    'http://192.168.0.5:11434/api/generate',
    json={
        "model": "llama3",
        "prompt": "Explain quantum theory briefly",
        "stream": True
    },
    stream=True
)

for line in response.iter_lines():
    if line:
        data = json.loads(line.decode("utf-8"))
        print(data.get("response", ""),end="", flush=True)