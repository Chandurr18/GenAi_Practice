import requests
import faiss
import numpy as np

documents = [
    "Machine learning is a subset of AI",
    "Deep learning uses neural networks",
    "FAISS is used for vector similarity search",
    "HNSW is an ANN algorithm",
    "IVF helps in fast vector search",
    "ANN means Artificial Neural Networks",
    "ANN means Approximate nearest neighbor",
    "Transformers are used in NLP"
]


query = "What is ANN search?"

docEmbResponse = requests.post('http://192.168.0.13:8000/embed',
                        json={
                            "texts": documents,
                            "isDense": True,
                        })
docEmbeddings = docEmbResponse.json()["dense_vecs"]

queryEmbResponse = requests.post('http://192.168.0.13:8000/embed',
                                 json={
                                     "texts": [query],
                                     "isDense": True
                                 })
queryEmbeddings = queryEmbResponse.json()["dense_vecs"]

dimensions = len(docEmbeddings[0]) # Dimensions : 1024

index = faiss.IndexFlatL2(dimensions) # Brute, finds euclidean distance for each vector
index.add(np.array(docEmbeddings).astype('float32'))

k = len(documents)
distances, indices = index.search(np.array(queryEmbeddings).astype('float32'), k) # Search Query

for i in range(k):
    idx = indices[0][i]
    print(idx, documents[idx], "| Distance:", distances[0][i])