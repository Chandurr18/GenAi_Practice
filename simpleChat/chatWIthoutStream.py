import requests;

response = requests.post('http://192.168.0.5:11434/api/generate',
    json={
        "model": "qwen2.5:7b",
        "prompt": "Hi",
        "stream": False
    },
    )

print(response.json()['response']);