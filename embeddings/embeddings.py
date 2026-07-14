import requests


sentences = ['What is Ai?', "Hello Bike!!"]
response = requests.post('http://192.168.0.13:8000/embed',
                        json={
                            "texts": sentences,
                            "isDense": True,
                        })

print(response.json()["dense_vecs"], len(response.json()["dense_vecs"]))