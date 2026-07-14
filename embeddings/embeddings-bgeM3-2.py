import numpy as np
from FlagEmbedding import BGEM3FlagModel

model = BGEM3FlagModel('BAAI/bge-m3')

query = "What is AI?"

docs = [
    "Ai is artificial Intelligence",
    "Cooking food is ai",
    "Bike is good"
]

query_vec = model.encode([query])["dense_vecs"][0]
docs_vecs = model.encode(docs)['dense_vecs']

scores = np.dot(docs_vecs, query_vec)

print(scores)