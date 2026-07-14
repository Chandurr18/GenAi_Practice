from sklearn.metrics.pairwise import cosine_similarity
import requests
import re

text = """
Machine learning is a field of AI that focuses on learning from data.

Machine Learning is very Good.

Deep learning is a subset of machine learning that uses neural networks.

Transformers are a type of model used in NLP tasks like translation and summarization.

RAG combines retrieval with generation to improve accuracy.
"""

def semantic(text, threshold=0.7):
    # Better sentence splitting
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    # Get embeddings
    response = requests.post(
        'http://192.168.0.3:8000/embed',
        json={
            "texts": sentences,
            "isDense": True,
        }
    )

    embeddings = response.json()["dense_vecs"]

    chunks = []
    current_chunk = [sentences[0]]

    for i in range(1, len(sentences)):
        sim = cosine_similarity(
            [embeddings[i - 1]],
            [embeddings[i]]
        )[0][0] 

        if sim > threshold:
            current_chunk.append(sentences[i])
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentences[i]]

    chunks.append(" ".join(current_chunk))
    return chunks


chunks = semantic(text, threshold=0.65)

print(chunks)
for i, c in enumerate(chunks):
    print(f"\nChunk {i+1}:\n{c}")