from fastapi import FastAPI;
from fastapi.middleware.cors import CORSMiddleware;
from fastapi.responses import StreamingResponse;
import requests
import json

app = FastAPI();

# Allow frontend talk to backend 
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)


def streamLLm(prompt: str):
    print('inside llm', prompt);
    try:
        response = requests.post(
            'http://192.168.0.5:11434/api/generate',
            json={
                "model": 'qwen2.5:7b',
                "prompt": f"""
                    Answer strictly in English.
                    Never include Chinese characters or translations.

                    Explain clearly:

                    {prompt}
                """,
                "stream": True
            },
            stream=True
        )
        
        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode('utf-8'))
                token = data.get("response", "")
                print('token', prompt, end="");
                yield token;
    except Exception as e:
        print("ERROR:", e)
        return {"error": str(e)}

@app.get('/getResponse')
def getLLMRespone(prompt: str):
    return StreamingResponse(streamLLm(prompt), media_type="text/plain")