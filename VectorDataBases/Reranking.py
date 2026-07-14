# Inverted File Index Alg

import requests
import faiss
import numpy as np
from FlagEmbedding import FlagReranker

documents = [
    "Machine learning is a subset of AI",
    "Deep learning uses neural networks",
    "FAISS is used for vector similarity search",
    "HNSW is an ANN algorithm",
    "IVF helps in fast vector search",
    "ANN means Artificial Neural Networks",
    "ANN means Approximate Nearest Neighbor",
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

nlist = 4    # number of clusters
m = 8        # number of sub-vectors
nbits = 3    # bits per sub-vector

quantizer = faiss.IndexFlatL2(dimensions)

index = faiss.IndexIVFPQ(
    quantizer,
    dimensions,
    nlist,
    m,
    nbits
)

# NOTE: IVF+PQ requires training before adding vectors.
index.train(np.array(docEmbeddings).astype('float32'))
# This step: Runs k-means clustering, Creates nlist centroids

index.add(np.array(docEmbeddings).astype('float32'))

index.nprobe = 2  # number of clusters to search
k = 4

distances, indices = index.search(np.array(queryEmbeddings).astype('float32'), k)

for i in range(k):
    idx = indices[0][i]
    print(idx, documents[idx], "| Distance:", distances[0][i])

reranker = FlagReranker('BAAI/bge-reranker-large', use_fp16=True)

canditates = [documents[i] for i in indices[0]]

pairs = [[query, doc] for doc in canditates]

scores = reranker.compute_score(pairs)

sorted_idx = np.argsort(scores)[::-1]

top_k_idx = sorted_idx[:3] # k = 3

final_result = [canditates[i] for i in top_k_idx]

print()
for doc in final_result:
    print(doc)
