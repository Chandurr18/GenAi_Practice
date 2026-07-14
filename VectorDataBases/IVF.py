# Inverted File Index Alg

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

# Number of clusters
nlist = 1  # small for demo (increase later)

quantizer = faiss.IndexFlatL2(dimensions) # used for clustering

index = faiss.IndexIVFFlat(quantizer, dimensions, nlist)

# NOTE: IVF requires training before adding vectors.
index.train(np.array(docEmbeddings).astype('float32'))
# This step: Runs k-means clustering, Creates nlist centroids

index.add(np.array(docEmbeddings).astype('float32'))

index.nprobe = 1  # how many clusters to search

k = len(documents)

distances, indices = index.search(np.array(queryEmbeddings).astype('float32'), k)

for i in range(k):
    idx = indices[0][i]
    print(idx, documents[idx], "| Distance:", distances[0][i])