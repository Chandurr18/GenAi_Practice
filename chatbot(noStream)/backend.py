from fastapi import FastAPI;
from fastapi.middleware.cors import CORSMiddleware;
import requests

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

@app.get('/getResponse')
def getResponseFromLLM(prompt: str):
    try:
        response = requests.post(
            'http://192.168.0.5:11434/api/generate',
            json={
                "model": 'qwen2.5:7b',
                "prompt": f"""
                    You must respond ONLY in English.
                    Do not use any Chinese characters.

                    Explain clearly:

                    {prompt}
                """,
                "stream": False
            },
        )
        return {"prompt" : prompt,"response": response, "message": response.json().get("response","")}
    except Exception as e:
        print("ERROR:", e)
        return {"error": str(e)}
